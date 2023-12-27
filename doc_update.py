#!/usr/bin/env python3

"""
import os
import sys
import fileinput

textToSearch1 = "5.6"
textToSearch2 = "-56"
textToReplace = "5.7"
print("File to perform Search-Replace on:")
print("########################")
fileToSearch1 = 'inventories/evpn_symmetric/README AIR.md'
fileToSearch2 = 'inventories/evpn_symmetric/README.md'
fileToSearch3 = 'inventories/evpn_symmetric/group_vars/common.yml'
fileSAVE = 'inventories/evpn_symmetric/README-test.md'

#tempFile = open(fileToSearch2, 'r+')

#for line in fileinput.input(fileToSearch2):
#    if textToSearch in line:
#        print(f'Match Found: {line}')
#    else:
#        print(f'Match NOT Found: {textToReplace}')
#    tempFile.write(line.replace(textToSearch, textToReplace))
#tempFile.close()
print("########################")
# Read in the file
with open(fileToSearch2, 'r') as file:
    filedata = file.readlines()
#    print(filedata)
    for line in filedata:
#        if textToSearch1 in line:
#            print(f'Match Found: {line}')
        if textToSearch2 in line:
            print(f'Match Found: {line}')
     
    
    

# Replace the target string
#filedata = filedata.replace('abcd', 'ram')

# Write the file out again
with open(fileSAVE, 'w') as file:
    file.write(filedata)
print("########################")

"""

import re
#defining the replace method
def replace(filePath, text, subs, flags=0):
    
   #open the file
   with open(filePath, "r+") as file:
       #read the file contents
       file_contents = file.read()
       text_pattern = re.compile(re.escape(text), flags)
       file_contents = text_pattern.sub(subs, file_contents)
       file.seek(0)
       file.truncate()
       file.write(file_contents)
       
file1 = "inventories/evpn_symmetric/README.md"
file2 = "inventories/evpn_symmetric/group_vars/all/common.yml"
file3 = "inventories/evpn_symmetric/README AIR.md"
in1 = "5.6"
out1 = "5.7"
in2 = "-56"
out2 = "-57"
#calling the replace method
replace(file1, in1, out1)
replace(file1, in2, out2)
replace(file2, in1, out1)
replace(file3, in1, out1)
replace(file3, in2, out2)