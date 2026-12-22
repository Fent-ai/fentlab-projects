using System;
using System.Collections.Generic;
using System.Linq;

namespace TheatreApp
{
    public static class AnalyticsEngine
    {
        public static (int length, int startId) FindLongestRisingRun(List<TheatreRecord> records)
        {
            if (records == null || records.Count == 0)
                throw new ArgumentException("Empty records");

            var sorted = records.OrderBy(r => r.Id).ToList();
            
            int maxLength = 0;
            int bestStartId = 0;
            
            int currentLength = 0;
            int currentStartId = sorted[0].Id;

            for (int i = 0; i < sorted.Count; i++)
            {
                if (i > 0 && sorted[i].Value > sorted[i - 1].Value)
                {
                    currentLength++;
                }
                else
                {
                    currentLength = 1;
                    currentStartId = sorted[i].Id;
                }

                if (currentLength > maxLength)
                {
                    maxLength = currentLength;
                    bestStartId = currentStartId;
                }
                else if (currentLength == maxLength)
                {
                    if (currentStartId < bestStartId) bestStartId = currentStartId;
                }
            }

            return (maxLength, bestStartId);
        }
    }
}
