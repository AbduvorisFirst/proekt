from django.db import models




class Ctg(models.Model):
    name =  models.CharField(max_length=20)
    post = models.CharField(max_length=56, null=True, blank=True)




class Post(models.Model):
    ctg =  models.ForeignKey(Ctg, on_delete=models.CASCADE,related_name="post")
    name =  models.CharField(max_length=20)
    image = models.ImageField(upload_to="image/",null=True,blank=True,)
    short_description = models.TextField(related_name="short_D")
    description =  models.TextField()
    created = models.DateTimeField(auto_now_add=True)


