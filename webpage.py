import re

def read_file(filepath):
    with open(filepath , 'r') as file:
        return file.read()
    
def extract_url(txt):
    pattern = r'https?://[^/s"\']+'
    return re.findall(pattern,txt)

def main():
    text = read_file("webpage.txt")
    url = extract_url(text)
    print("URL found:")
    for urls in url:
        print(f"--{urls}")

if __name__ == "__main__":
    main()