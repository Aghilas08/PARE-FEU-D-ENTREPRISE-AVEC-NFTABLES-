import subprocess

def ping (hote) :
    tache = subprocess.run (["ping", "-c", "4", hote], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    stdout , stderr = tache.communicate()
    if tache.returncode == 0 :
        print(stdout.decode('utf-8'))
        print (f"{hote} est joignable")
    else :
        print(stdout.decode('utf-8'))
        print (f"{hote} n'est pas joignable")


mes_hotes = ["FW" , "DNS-rec" , "server-web" , "back-up"]
for ip in mes_hotes :
    ping(ip)