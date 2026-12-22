using System;
using System.Collections.Generic;
using System.Linq;

namespace ShipmentWeightCoverage
{
    class Program
    {
        static void Main(string[] args)
        {
            Registry registry = new Registry();
            string line;
            while ((line = Console.ReadLine()) != null)
            {
                if (string.IsNullOrWhiteSpace(line)) continue;
                
                string[] tokens = line.Split(new[] { ' ', '\t' }, StringSplitOptions.RemoveEmptyEntries);
                if (tokens.Length == 0) continue;

                string command = tokens[0];
                ProcessCommand(command, tokens, registry);
            }
        }

        static void ProcessCommand(string command, string[] tokens, Registry registry)
        {
            try
            {
                switch (command)
                {
                    case "ADD":
                        if (tokens.Length == 4 && IsValidDigits(tokens, 1, 4))
                        {
                            int id = int.Parse(tokens[1]);
                            int group = int.Parse(tokens[2]);
                            int weight = int.Parse(tokens[3]);
                            if (registry.Add(id, group, weight))
                                Console.WriteLine("OK");
                            else
                                Console.WriteLine("ERR");
                        }
                        else Console.WriteLine("ERR");
                        break;

                    case "GET":
                        if (tokens.Length == 2 && IsValidDigits(tokens, 1, 2))
                        {
                            int id = int.Parse(tokens[1]);
                            var record = registry.Get(id);
                            if (record != null)
                                Console.WriteLine($"{record.Group} {record.Weight}");
                            else
                                Console.WriteLine("ERR");
                        }
                        else Console.WriteLine("ERR");
                        break;

                    case "COUNT":
                        if (tokens.Length == 2 && IsValidDigits(tokens, 1, 2))
                        {
                            int group = int.Parse(tokens[1]);
                            int count = registry.Count(group);
                            if (count != -1)
                                Console.WriteLine(count);
                            else
                                Console.WriteLine("ERR");
                        }
                        else Console.WriteLine("ERR");
                        break;

                    case "RUN":
                        if (tokens.Length == 3 && IsValidDigits(tokens, 1, 3))
                        {
                            int group = int.Parse(tokens[1]);
                            int limit = int.Parse(tokens[2]);
                            if (limit < 1 || limit > 9999)
                            {
                                Console.WriteLine("ERR");
                                return;
                            }

                            var records = registry.GetRecordsByGroup(group);
                            if (records == null || records.Count == 0)
                            {
                                Console.WriteLine("ERR");
                            }
                            else
                            {
                                int result = Calculator.CalculateUnused(records, limit);
                                Console.WriteLine(result);
                            }
                        }
                        else Console.WriteLine("ERR");
                        break;

                    case "TRY":
                        if (tokens.Length == 4 && IsValidDigits(tokens, 1, 4))
                        {
                            int id = int.Parse(tokens[1]);
                            int group = int.Parse(tokens[2]);
                            int limit = int.Parse(tokens[3]);

                            var record = registry.Get(id);
                            if (record == null || group < 1 || group > 9 || limit < 1 || limit > 9999)
                            {
                                Console.WriteLine("ERR");
                                return;
                            }

                            var records = registry.GetRecordsByGroup(group);
                            var filtered = records.Where(r => r.Id != id).ToList();
                            
                            if (filtered.Count == 0)
                            {
                                Console.WriteLine("ERR");
                            }
                            else
                            {
                                int result = Calculator.CalculateUnused(filtered, limit);
                                Console.WriteLine(result);
                            }
                        }
                        else Console.WriteLine("ERR");
                        break;

                    default:
                        Console.WriteLine("ERR");
                        break;
                }
            }
            catch
            {
                Console.WriteLine("ERR");
            }
        }

        private static bool IsValidDigits(string[] tokens, int start, int end)
        {
            if (tokens.Length < end) return false;
            for (int i = start; i < end; i++)
            {
                if (!int.TryParse(tokens[i], out _)) return false;
                foreach (char c in tokens[i])
                {
                    if (!char.IsDigit(c)) return false;
                }
            }
            return true;
        }
    }
}
