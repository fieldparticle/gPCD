Help
## --------------------------------------- Install Python in VSCode
### Python directory on install
** Python is globally installed. Command to find directory
```python
$ python -c "import sys; print(sys.executable)"
or
$ py -0p
```
### Default is:
	C:\Users\jb2nd\AppData\Local\Python\pythoncore-3.15-64\python.exe


## List packages at global site:
	python -m site --user-site
	
## Install packages globally
    python -m pip install --user numpy scipy matplotlib pandas
 
 
```python
$ git clone https://github.com/fieldparticle/gPCD.git j:\gPCD
```

## --------------------------------------  Confgiure GIT credentials
## **1. Configure Git Credential Manager**

```bash
git config --global credential.helper manager
```

## **2. Initiate authentication**

```bash
git credential-manager github login
```

This should open your browser, where you can sign in to GitHub and authorize Git Credential Manager.

## **3. Push your changes**

```bash
git push
```

Your credentials will be securely stored in Windows Credential Manager, so you should not need to log in each time.

## **4. Verify your authenticated GitHub account**

```bash
git credential-manager github list
```

If Git Credential Manager is not recognized, check whether it is installed:

```bash
git credential-manager --version
```

It is normally included with Git for Windows.

**You do not need to create a personal access token manually** when using browser-based authentication through Git Credential Manager.