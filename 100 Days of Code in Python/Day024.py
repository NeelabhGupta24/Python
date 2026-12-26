'''
with open("filename.txt",r,encoding = "utf-8") as filevar:
    print(filevar.read())   #Reads entire fil, not does not work with w format 
                            #With open automatically handles file closing
                            #Encoding is important for backwards compatibality
                            #r opens data as string
    for line in filevar:
        print(line.strip()) #Reads line by line
                            #.strip() removes trailing \\ characters such as extra newlines or tabs
'''