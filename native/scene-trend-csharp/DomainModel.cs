using System.Collections.Generic;
using System.Linq;

namespace TheatreApp
{
    public class TheatreRecord
    {
        public int Id { get; set; }
        public int Group { get; set; }
        public int Value { get; set; }
    }

    public class TheatreState
    {
        private readonly Dictionary<int, TheatreRecord> _records = new Dictionary<int, TheatreRecord>();

        public bool AddRecord(int id, int group, int value)
        {
            if (id < 1 || id > 99 || group < 1 || group > 9 || value < 0 || value > 99)
                return false;

            if (_records.ContainsKey(id))
                return false;

            _records.Add(id, new TheatreRecord { Id = id, Group = group, Value = value });
            return true;
        }

        public TheatreRecord GetRecord(int id)
        {
            if (id < 1 || id > 99) return null;
            return _records.ContainsKey(id) ? _records[id] : null;
        }

        public int CountGroup(int group)
        {
            if (group < 1 || group > 9) return -1;
            return _records.Values.Count(r => r.Group == group);
        }

        public List<TheatreRecord> GetRecordsInGroup(int group)
        {
            if (group < 1 || group > 9) return null;
            return _records.Values.Where(r => r.Group == group).ToList();
        }
    }
}
