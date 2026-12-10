import requests #step1
BASE = "https://jsonplaceholder.typicode.com"

r = requests.get(BASE+"/posts/1") #step2
print(r.status_code) #200 if success
print(r.json()['title'])

r2 = requests.get(BASE+"/posts")#step3
print(len(r2.json()))
posts = r2.json()
t5= sorted(posts[:5],key= lambda x:x["title"] )
for i in t5:
    print(i["title"])



r3 = requests.get(BASE+"/posts",params={"userId":2})#step4
print(len(r3.json())) 

#got stuck on 5 
new_post = {"title": "abc", "body":"123","userId":"1"}
r6 = requests.post(BASE+"/posts",json=new_post)
print(r6.status_code,r6.json())


r5 = requests.get(BASE+"/posts/99999") #step6 
print(r5.status_code) 

#step7
def get_post(post_id):
    r = requests.get(BASE+"/posts/"+str(post_id))
    status = r.status_code 
    if status == 200:
        title = r.json()['title']
        return title
    else:
        return"not found" 
a=get_post(1) 
print(a)
