import requests 

def fetchingimg(name):
    try:
        res = requests.get(f"https://api.github.com/users/{name}")
        data = res.json()
        print(data)
        return data['avatar_url']
    except:
        print("not find")
        return("none")

class UserModel:
    users = [
        {"id": 1, "name": "João", "email":"joaop@gmail.com","img" : "none"},
        {"id": 2, "name": "Ale", "email":"ale@gmail.com", "img" : "none"},
        {"id": 3, "name": "Edu", "email":"edu@gmail.com", "img" : "none"},
        {"id": 4, "name": "Gui", "email":"gui@gmail.com", "img" : "none"}

    ]
    def getAll(self):
        return self.users
    
    def getOneById(self,id):
        
        for user in self.users:
            if user['id'] == id:
                return user
        
        return None
    def create(self,userDict):
        print(userDict)
        if userDict['name'] and userDict['email']:
            print("ola")
            self.users.append({"id": len(self.users)+1, "name": userDict["name"], "email": userDict["email"],"img": fetchingimg(userDict['name'])}) 
    
    def deleteByEmail(self,email):
        for user in self.users:
            if user['email'] == email:
                userToBeRemoved = user
                self.users.remove(userToBeRemoved)