# Cron Job Setup for Automated Event Scraping

## What is Cron?

Cron is a time-based job scheduler in Unix-like operating systems. It allows you to run scripts automatically at specified intervals.

## Setting Up Cron Job

### 1. Open Crontab Editor

```bash
crontab -e
```

### 2. Add Cron Job Entry

Choose one of the following based on your needs:

#### Run Every 6 Hours
```
0 */6 * * * cd /path/to/event-tracker && python3 event_scraper.py jaipur >> /path/to/event-tracker/cron.log 2>&1
```

#### Run Every 12 Hours (at midnight and noon)
```
0 0,12 * * * cd /path/to/event-tracker && python3 event_scraper.py jaipur >> /path/to/event-tracker/cron.log 2>&1
```

#### Run Daily at 9 AM
```
0 9 * * * cd /path/to/event-tracker && python3 event_scraper.py jaipur >> /path/to/event-tracker/cron.log 2>&1
```

#### Run Every Monday at 8 AM
```
0 8 * * 1 cd /path/to/event-tracker && python3 event_scraper.py jaipur >> /path/to/event-tracker/cron.log 2>&1
```

### 3. Replace Paths

Replace `/path/to/event-tracker` with the actual path where you saved the project.

Example:
```
0 */6 * * * cd /home/user/event-tracker && python3 event_scraper.py jaipur >> /home/user/event-tracker/cron.log 2>&1
```

### 4. Save and Exit

- In nano: Press `Ctrl+X`, then `Y`, then `Enter`
- In vim: Press `Esc`, type `:wq`, press `Enter`

## Cron Schedule Format

```
* * * * * command to execute
│ │ │ │ │
│ │ │ │ └─── Day of week (0-7, where 0 and 7 are Sunday)
│ │ │ └───── Month (1-12)
│ │ └─────── Day of month (1-31)
│ └───────── Hour (0-23)
└─────────── Minute (0-59)
```

## Common Schedules

| Schedule | Cron Expression | Description |
|----------|----------------|-------------|
| Every 6 hours | `0 */6 * * *` | At minute 0 of every 6th hour |
| Every 12 hours | `0 */12 * * *` | At midnight and noon |
| Daily at 9 AM | `0 9 * * *` | Every day at 9:00 AM |
| Every Monday | `0 8 * * 1` | Every Monday at 8:00 AM |
| Twice daily | `0 9,21 * * *` | At 9 AM and 9 PM |
| Every 4 hours | `0 */4 * * *` | At minute 0 of every 4th hour |

## Verify Cron Job

### List all cron jobs
```bash
crontab -l
```

### Check cron logs
```bash
tail -f /path/to/event-tracker/cron.log
```

### Check system cron logs (Ubuntu/Debian)
```bash
grep CRON /var/log/syslog
```

## Troubleshooting

### Job not running?

1. **Check cron service status**
   ```bash
   sudo service cron status
   ```

2. **Ensure script has execute permissions**
   ```bash
   chmod +x /path/to/event-tracker/event_scraper.py
   ```

3. **Use absolute paths**
   - For Python: `/usr/bin/python3` instead of `python3`
   - For project: Full path like `/home/user/event-tracker`

4. **Check cron log file**
   ```bash
   cat /path/to/event-tracker/cron.log
   ```

### Common Issues

**Issue**: Cron runs but Excel file not updated
- **Solution**: Check file permissions on the Excel file

**Issue**: "command not found" error
- **Solution**: Use full path to Python: `/usr/bin/python3`

**Issue**: Import errors
- **Solution**: Add Python path to cron:
  ```
  PATH=/usr/local/bin:/usr/bin:/bin
  0 */6 * * * cd /path/to/event-tracker && python3 event_scraper.py jaipur
  ```

## Alternative: Using Python Scheduler

If cron is complex, use the built-in Python scheduler:

```bash
# Run in background
nohup python3 scheduler.py jaipur 6 > scraper.log 2>&1 &
```

To stop:
```bash
# Find process ID
ps aux | grep scheduler.py

# Kill process
kill <PID>
```

## Windows Task Scheduler

For Windows users:

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (e.g., Daily, every 6 hours)
4. Set action: Start a program
   - Program: `python`
   - Arguments: `event_scraper.py jaipur`
   - Start in: `C:\path\to\event-tracker`

## Best Practices

1. **Use absolute paths** everywhere
2. **Redirect output** to log files for debugging
3. **Test manually** before setting up cron
4. **Monitor logs** regularly
5. **Set reasonable intervals** (6-12 hours recommended)
6. **Handle errors** gracefully in your script

## Testing Your Cron Job

Before setting up cron, test the command manually:

```bash
cd /path/to/event-tracker && python3 event_scraper.py jaipur
```

If this works, the cron job should work too!
