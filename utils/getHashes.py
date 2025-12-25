import subprocess

def get_origin_remote_hashes():
    result = subprocess.run(
        ["git","-C","git" ,"show-ref"],
        capture_output=True,
        text=True,
        check=True
    )

    hashes = []
    for line in result.stdout.splitlines():
        sha, ref = line.split()
        if ref.startswith("refs/remotes/origin/"):
            hashes.append(sha)

    return list(set(hashes))

def resolve_object_type(hash):
    result = subprocess.run(
        ["git","-C","git" ,"cat-file" , "-t" , hash],
        capture_output=True,
        text=True,
        check=True
    )

    return result.stdout.strip()

# usage
if __name__ == "__main__" :
    print(get_origin_remote_hashes())
