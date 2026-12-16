import os
import random
from datetime import datetime, timedelta

start_date = datetime(2026, 1, 1)
end_date = datetime.now()

current_date = start_date
while current_date <= end_date:
  
    num_commits = random.randint(1, 4)
    for _ in range(num_commits):
        date_str = current_date.strftime('%Y-%m-%d 12:00:00')
        with open('activity.txt', 'a') as f:
            f.write(f'{date_str}\n')
        
        os.system('git add activity.txt')
        os.system(f'GIT_AUTHOR_DATE="{date_str}" GIT_COMMITTER_DATE="{date_str}" git commit -m "daily update"')
    
    current_date += timedelta(days=1)

print("Selesai! Tinggal git push.")
