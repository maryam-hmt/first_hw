import os
def creat_files(n_files:int):
    if os.path.exists("myyy_fil"):
        pass
    else:
        os.mkdir("myyy_fil")
    for i in range(1,n_files):
        f=open(file=f"myyy_fil/file_{i}",mode="w")
    return f"{n_files} created"
print(creat_files(n_files=10))











