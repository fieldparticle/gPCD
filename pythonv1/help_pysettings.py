Help

** Python is globally installed. Command to find directory
$ python -c "import sys; print(sys.executable)"
or
$ py -0p
>
	C:\Users\jb2nd\AppData\Local\Python\pythoncore-3.15-64\python.exe

** List global site:
    python -m site --user-site
** List packages at global site:
    python -m pip list --user
    
** python --version
    
** For subdirectoires
setx PYTHONPATH "J:\gPCD"
	
** install packages globally
    python -m pip install --user numpy scipy matplotlib pandas
 
 
 
*** git clone https://github.com/fieldparticle/gPCD.git j:\gPCD

Since you are using Git Bash on Windows and cloned using HTTPS, use **Git Credential Manager** to authenticate with GitHub.

