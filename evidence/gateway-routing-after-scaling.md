# Part C - Gateway Routing After Redirect Scaling

After scaling Redirect from 3 to 5 replicas, five requests were sent through:

http://localhost:20711/r/DGQPsI

All requests returned HTTP 302 Found and redirected to:

https://www.google.com

The X-Served-By response header showed requests handled by:
- redirect/a947496bf8cf
- redirect/8f61a72ac3d6

Conclusion: The Gateway continued routing requests successfully after Redirect was scaled, without being restarted.
