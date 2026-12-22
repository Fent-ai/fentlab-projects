using System.Collections.Generic;
using System.Linq;

namespace ShipmentWeightCoverage
{
    public static class Calculator
    {
        public static int CalculateUnused(List<ShipmentRecord> records, int allowance)
        {
            var sorted = records.OrderBy(r => r.Weight).ThenBy(r => r.Id).ToList();
            int currentAllowance = allowance;
            foreach (var record in sorted)
            {
                if (record.Weight <= currentAllowance)
                {
                    currentAllowance -= record.Weight;
                }
                else
                {
                    break;
                }
            }
            return currentAllowance;
        }
    }
}
