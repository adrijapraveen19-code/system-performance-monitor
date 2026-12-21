import psutil, pyodbc, time

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;DATABASE=SystemInfo;"
    "Trusted_Connection=yes;TrustServerCertificate=yes;"
)
cur = conn.cursor()

while True:
    st = psutil.cpu_stats()
    vm = psutil.virtual_memory()
    net = psutil.net_io_counters()
    cur.execute(
        "INSERT INTO performance (cpu_percent, mem_percent, cpu_interrupts, "
        "cpu_syscalls, mem_used_gb, mem_free_gb, bytes_sent, bytes_recv, disk_percent) "
        "VALUES (?,?,?,?,?,?,?,?,?)",
        psutil.cpu_percent(), vm.percent, st.interrupts, st.syscalls,
        vm.used / 1e9, vm.available / 1e9, net.bytes_sent, net.bytes_recv,
        psutil.disk_usage("C:\\").percent,
    )
    conn.commit()
    print("inserted", psutil.cpu_percent())
    time.sleep(1)