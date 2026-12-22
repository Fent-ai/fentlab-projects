using System;
using System.Collections.Generic;
using System.Linq;

namespace TheatreApp
{
    class Program
    {
        static void Main(string[] args)
        {
            TheatreState state = new TheatreState();
            string line;
            while ((line = Console.ReadLine()) != null)
            {
                line = line.Trim();
                if (string.IsNullOrWhiteSpace(line)) continue;

                string[] parts = line.Split(new[] { ' ', '\t' }, StringSplitOptions.RemoveEmptyEntries);
                if (parts.Length == 0) continue;

                string command = parts[0].ToUpper();

                switch (command)
                {
                    case "ADD":
                        if (parts.Length == 4 && IsUnsigned(parts[1]) && IsUnsigned(parts[2]) && IsUnsigned(parts[3]))
                        {
                            if (int.TryParse(parts[1], out int id) && 
                                int.TryParse(parts[2], out int group) && 
                                int.TryParse(parts[3], out int value))
                            {
                                if (state.AddRecord(id, group, value))
                                    Console.WriteLine("OK");
                                else
                                    Console.WriteLine("ERR");
                            }
                            else Console.WriteLine("ERR");
                        }
                        else Console.WriteLine("ERR");
                        break;

                    case "GET":
                        if (parts.Length == 2 && IsUnsigned(parts[1]))
                        {
                            if (int.TryParse(parts[1], out int getId))
                            {
                                var rec = state.GetRecord(getId);
                                if (rec != null)
                                    Console.WriteLine($"{rec.Group} {rec.Value}");
                                else
                                    Console.WriteLine("ERR");
                            }
                            else Console.WriteLine("ERR");
                        }
                        else Console.WriteLine("ERR");
                        break;

                    case "COUNT":
                        if (parts.Length == 2 && IsUnsigned(parts[1]))
                        {
                            if (int.TryParse(parts[1], out int countGroup))
                            {
                                int count = state.CountGroup(countGroup);
                                if (count != -1)
                                    Console.WriteLine(count);
                                else
                                    Console.WriteLine("ERR");
                            }
                            else Console.WriteLine("ERR");
                        }
                        else Console.WriteLine("ERR");
                        break;

                    case "RUN":
                        if (parts.Length == 2 && IsUnsigned(parts[1]))
                        {
                            if (int.TryParse(parts[1], out int runGroup))
                            {
                                var records = state.GetRecordsInGroup(runGroup);
                                if (records == null || records.Count == 0)
                                {
                                    Console.WriteLine("ERR");
                                }
                                else
                                {
                                    try
                                    {
                                        var result = AnalyticsEngine.FindLongestRisingRun(records);
                                        Console.WriteLine($"{result.length} {result.startId}");
                                    }
                                    catch
                                    {
                                        Console.WriteLine("ERR");
                                    }
                                }
                            }
                            else Console.WriteLine("ERR");
                        }
                        else Console.WriteLine("ERR");
                        break;

                    case "TRY":
                        if (parts.Length == 4 && IsUnsigned(parts[1]) && IsUnsigned(parts[2]) && IsUnsigned(parts[3]))
                        {
                            if (int.TryParse(parts[1], out int tryId) && 
                                int.TryParse(parts[2], out int tryAmount) && 
                                int.TryParse(parts[3], out int tryGroup))
                            {
                                var rec = state.GetRecord(tryId);
                                if (rec != null && tryAmount >= 0 && tryAmount <= 99)
                                {
                                    var records = state.GetRecordsInGroup(tryGroup);
                                    if (records == null || records.Count == 0)
                                    {
                                        Console.WriteLine("ERR");
                                    }
                                    else
                                    {
                                        // Create a deep copy for the preview
                                        var previewRecords = records.Select(r => new TheatreRecord 
                                            { Id = r.Id, Group = r.Group, Value = r.Value }).ToList();
                                        
                                        var target = previewRecords.FirstOrDefault(r => r.Id == tryId);
                                        if (target != null)
                                        {
                                            target.Value = tryAmount;
                                        }

                                        try
                                        {
                                            var result = AnalyticsEngine.FindLongestRisingRun(previewRecords);
                                            Console.WriteLine($"{result.length} {result.startId}");
                                        }
                                        catch
                                        {
                                            Console.WriteLine("ERR");
                                        }
                                    }
                                }
                                else Console.WriteLine("ERR");
                            }
                            else Console.WriteLine("ERR");
                        }
                        else Console.WriteLine("ERR");
                        break;

                    default:
                        Console.WriteLine("ERR");
                        break;
                }
            }
        }

        private static bool IsUnsigned(string s)
        {
            if (string.IsNullOrEmpty(s)) return false;
            foreach (char c in s)
            {
                if (!char.IsDigit(c)) return false;
            }
            if (!int.TryParse(s, out _)) return false;
            return true;
        }
    }
}
