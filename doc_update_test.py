#!/usr/bin/env python3
""" Python script updating documents with latest version and playbook file for CL banner conf"""

import re
import argparse
import sys
import os
import git
from git import Repo
import os,subprocess


#defining the replace method
def replace(arg_file, arg_search, arg_replace, flags=0):
    """ Function replaces a specific text in a entire document"""

   #open the file
    fpath = os.path.join(arg_file)
    with open(fpath, "r+") as file:
       #read the file contents
        file_contents = file.readlines()
        text_pattern = re.compile(re.escape(arg_search), flags)
#        find_text = re.findall(re.escape(arg_search), file_contents, flags=re.MULTILINE)
        file.seek(0)
        file.truncate()
        for line in file_contents:
#            if re.findall(text_pattern, line):
            if arg_search in line:
                print(f"{arg_search} : {line}", end='')
                line = line.replace(arg_search, arg_replace)
#                line = text_pattern.sub(arg_replace, line)
                print(f"{arg_replace} : {line}", end='')
            file.write(line)


def main():
        
    parser = argparse.ArgumentParser()
    parser.add_argument('--file', type=str, help="Input filename for text to be replaced")
    parser.add_argument('--search', type=str, help="String to be searched and replaced")
    parser.add_argument('--replace', type=str, help="String to replace")
    parser.add_argument("--dailybuild", type=str, nargs='?', const='', help="daily build number")
    args = parser.parse_args()
    

#    if args.dailybuild:
#        arg_dailybuild = args.dailybuild
    if args.file:
        arg_file = args.file
    if args.search:
        arg_search = args.search
    if args.replace:
### EXCLUDE DAILYBUILD argument ###
        arg_replace = args.replace
### INCLUDE DAILYBUILD argument ###
#        if args.dailybuild:
#            if ((args.file == "topology.dot") or (args.file == "topology_ext_netq.dot") or (args.file == "topology_test.dot")) and (os.getenv('AIR_ENV') == "INTERNAL"):
#                arg_replace = args.replace + "." + args.dailybuild
#            else:
#                arg_replace = args.replace
#        else:     
#            arg_replace = args.replace

    replace(arg_file, arg_search, arg_replace)


if __name__ == '__main__':
    main()

