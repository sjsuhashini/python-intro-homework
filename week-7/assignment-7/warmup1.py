filePath = '../data/notes.txt'
i=0;
with open(filePath, 'r') as file:
      for line in file:
        i+=1
        print(f"Line {i}: {line.strip()}")  

 