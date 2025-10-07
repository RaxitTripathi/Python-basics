# Exponential Backoff
# Problem: Implement an exponential backoff strategy that doubles the wait time between retries,
# starting from 1 second, but stops after 5 retries.

import time
waitTime=1
totalAttempts=5
attempts=0

for i in range(1,totalAttempts+1):
    print("Attempts",attempts+1,"Wait Time...",waitTime)
    time.sleep(waitTime)
    waitTime*=2
    attempts+=1
