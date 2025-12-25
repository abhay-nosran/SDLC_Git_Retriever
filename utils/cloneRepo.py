import subprocess 

def cloneRepo(gitUrl:str) -> None:
    subprocess.run(
        ["git" , "clone" , gitUrl , "git"],
        check=True 
    )
    
