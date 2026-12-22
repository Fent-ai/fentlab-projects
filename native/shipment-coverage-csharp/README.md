# Shipment weight coverage

How much weight can a dock still accept after loading its lightest shipments first? This small C# console program keeps a registry in memory and answers that question for synthetic orders. It can also preview the effect of removing one shipment without changing the registry.

## Try it

With the .NET 10 SDK, run `dotnet build -c Release` and then `dotnet run -c Release --no-build` in this directory. Use an isolated environment for generated code.

```text
ADD 7 2 8
ADD 3 2 5
ADD 9 2 3
RUN 2 12
TRY 9 2 12
GET 9
```

Expected output

```text
OK
OK
OK
4
7
2 3
```

The first load takes weights 3 and 5. The next shipment weighs 8, so 4 units remain. In the preview the 3-unit shipment is missing and only 5 fits. The last command confirms that the shipment is still registered.

## Commands

Send one uppercase command per line with spaces or tabs between fields. Use unsigned decimal integers. Blank lines are ignored.

| Command | Result |
| --- | --- |
| `ADD id dock weight` | Register a unique ID from 1 to 99, a dock from 1 to 9 and a weight from 0 to 99. |
| `GET id` | Print the dock and weight. |
| `COUNT dock` | Count shipments at that dock. |
| `RUN dock allowance` | Spend an allowance from 1 to 9999 in ascending weight order, breaking ties by ID. Print the remaining allowance. |
| `TRY id dock allowance` | Preview RUN without one existing shipment. The ID can belong to a different dock. |

Invalid commands and queries on empty loads print `ERR`. An empty dock has count zero. All records disappear when the process ends. The greedy rule can leave unused capacity even when another combination would fill it.

## Verification

Gemma 4 12B generated the original implementation. FentLab's Ren workflow applied a reviewed correction for command case and previews across docks. The corrected source passed six original reference cases and three additional boundary checks in isolated Docker runs. The extra cases cover cross-dock removal, invalid input and a preview that empties a dock. Vera reviewed the revised files before publication. The SDK project file is provided for local builds. The replay exercised the source with the lab's sandbox build configuration.
