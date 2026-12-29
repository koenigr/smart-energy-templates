# Smart meter simulator

Run with Python 3:

```sh
python3 simulate.py
```

The script prints one JSON reading per second. Each line contains a UTC
timestamp (`ts`), simulated power (`value`, in watts), unit (`unit`), and
zero-based sequence number (`seq`). Stop it with Ctrl+C.
