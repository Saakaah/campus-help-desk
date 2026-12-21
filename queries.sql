-- Query 1: Which devices currently need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair';

-- Query 2: How many devices are in each status?
SELECT status, COUNT(*) AS device_count
FROM devices
GROUP BY status;

-- Query 3: Which laptops are active and who has them?
SELECT device_id, assigned_to
FROM devices
WHERE device_type = 'Laptop' AND status = 'Active';
