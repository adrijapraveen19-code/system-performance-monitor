CREATE DATABASE SystemInfo;
GO
USE SystemInfo;
GO
CREATE TABLE performance (
  id INT IDENTITY PRIMARY KEY,
  ts DATETIME DEFAULT GETDATE(),
  cpu_percent DECIMAL(5,2),
  mem_percent DECIMAL(5,2),
  cpu_interrupts BIGINT,
  cpu_syscalls BIGINT,
  mem_used_gb DECIMAL(8,2),
  mem_free_gb DECIMAL(8,2),
  bytes_sent BIGINT,
  bytes_recv BIGINT,
  disk_percent DECIMAL(5,2)
);
