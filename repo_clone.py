#!/usr/bin/env python3
""" Python script updating documents with latest version and playbook file for CL banner conf"""

import re
import sys
import os
import git



evpn_demo_env = os.getenv('EVPN_DEMO_ENV')
CL_Version = os.getenv('VERSION')
CL_Version_old = os.getenv('VERSION_old')
Git_user = os.getenv('GIT_USER')
GIT = "git --git-dir=$PWD/.git"
GIT_DIR = '/builds/berkink/cumulus_ansible_modules/.git'
GIT_WORK_TREE = '/builds/berkink/'
Git_user = os.getenv('GIT_USER')
Git_token = os.getenv('GIT_TOKEN')
repo_clone_url = f"https://{Git_user}:${Git_token}@gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules.git"
local_repo = "/builds/berkink/docs"
branch_name = f"evpn_demo_nvue_{CL_Version}"
Commit_comment = f"added evpn_demo_nvue_{branch_name} branch"

file1 = f"{local_repo}/inventories/{evpn_demo_env}/README.md"
file2 = f"{local_repo}/inventories/{evpn_demo_env}/group_vars/all/common.yml"
file3 = f"{local_repo}/inventories/{evpn_demo_env}/README_AIR.md"
DOT_file = f"{local_repo}/topology.dot"
DOT_file_ext = f"{local_repo}/topology_ext_netq.dot"

in1 = f"{CL_Version_old}"
out1 = f"{CL_Version}"
CL_Version_old1=CL_Version_old.replace(".","")
in2 = f"-{CL_Version_old1}"
CL_Version1=CL_Version.replace(".","")
out2 = f"-{CL_Version1}"




#git clone https://$GIT_USER:$GIT_TOKEN@gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules.git
#cd cumulus_ansible_modules
#git checkout evpn_demo_nvue_5.x

def main():

    repo = git.Repo.clone_from(repo_clone_url, local_repo)
    for ref in repo.references:
        if branch_name == ref.name:
            print(f"Git branch 'evpn_demo_nvue_{CL_Version}' exists in the remote repository")
            repo.git.checkout(branch_name)
        else:
            print(f"Git branch 'evpn_demo_nvue_{CL_Version}' does NOT exist in the remote repository")
            repo.git.checkout('-b', branch_name)
            #calling the replace method
            replace(file1, in1, out1)
            replace(file1, in2, out2)
            replace(file2, in1, out1)
            replace(file3, in1, out1)
            replace(file3, in2, out2)
            replace(DOT_file, in1, out1)
            replace(DOT_file_ext, in1, out1)
            print(file1)
            # write to file in working directory
    #       repo.index.add(["test.txt"])
            repo.git.add(all=True)
    #        commit = repo.index.commit(Commit_comment)
            repo.git.commit(m=Commit_comment)
            repo.git.push('--set-upstream', 'origin', repo, '-o ci.skip')


if __name__ == '__main__':
    main()


#  git checkout -b 'evpn_demo_nvue_$CL_Version' 'evpn_demo_nvue_$CL_Version_old'
#  git config --global user.name $Git_user
#  git config --global user.email $Git_user@gmail.com
  
#  git add .
#  git commit -m "updated docs to $CL_Version" # --allow-empty
#  git push -o ci.skip -u origin 'evpn_demo_nvue_$CL_Version'



