using System;

class Program
{
    static void Main(string[] args)
    {
        string firstLine = Console.ReadLine();
        if (string.IsNullOrEmpty(firstLine) || !int.TryParse(firstLine, out int n))
        {
            return;
        }

        TicketManager manager = new TicketManager();
        for (int i = 0; i < n; i++)
        {
            string line = Console.ReadLine();
            if (string.IsNullOrEmpty(line)) continue;

            string[] parts = line.Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries);
            if (parts.Length == 0) continue;

            string command = parts[0].ToUpper();

            switch (command)
            {
                case "OPEN":
                    if (parts.Length > 1 && int.TryParse(parts[1], out int openId))
                    {
                        manager.Open(openId);
                    }
                    break;
                case "CANCEL":
                    if (parts.Length > 1 && int.TryParse(parts[1], out int cancelId))
                    {
                        manager.Cancel(cancelId);
                    }
                    break;
                case "NEXT":
                    Console.WriteLine(manager.Next());
                    break;
            }
        }
        Console.WriteLine($"PENDING {manager.Count}");
    }
}
