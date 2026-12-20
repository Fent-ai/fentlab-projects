using System.Collections.Generic;

public class TicketManager
{
    private readonly List<int> _queue = new List<int>();
    private readonly HashSet<int> _inQueue = new HashSet<int>();

    public void Open(int id)
    {
        if (!_inQueue.Contains(id))
        {
            _queue.Add(id);
            _inQueue.Add(id);
        }
    }

    public void Cancel(int id)
    {
        if (_inQueue.Contains(id))
        {
            _inQueue.Remove(id);
            _queue.Remove(id);
        }
    }

    public string Next()
    {
        if (_queue.Count == 0)
        {
            return "EMPTY";
        }

        int id = _queue[0];
        _queue.RemoveAt(0);
        _inQueue.Remove(id);
        return id.ToString();
    }

    public int Count => _queue.Count;
}
