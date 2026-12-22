using System;
using System.Collections.Generic;
using System.Linq;

namespace ShipmentWeightCoverage
{
    public class ShipmentRecord
    {
        public int Id { get; set; }
        public int Group { get; set; }
        public int Weight { get; set; }
    }

    public class Registry
    {
        private readonly Dictionary<int, ShipmentRecord> _records = new Dictionary<int, ShipmentRecord>();

        public bool Add(int id, int group, int weight)
        {
            if (id < 1 || id > 99 || group < 1 || group > 9 || weight < 0 || weight > 99)
                return false;

            if (_records.ContainsKey(id))
                return false;

            _records.Add(id, new ShipmentRecord { Id = id, Group = group, Weight = weight });
            return true;
        }

        public ShipmentRecord Get(int id)
        {
            if (id < 1 || id > 99) return null;
            return _records.TryGetValue(id, out var record) ? record : null;
        }

        public int Count(int group)
        {
            if (group < 1 || group > 9) return -1;
            return _records.Values.Count(r => r.Group == group);
        }

        public List<ShipmentRecord> GetRecordsByGroup(int group)
        {
            if (group < 1 || group > 9) return null;
            return _records.Values.Where(r => r.Group == group).ToList();
        }
    }
}
