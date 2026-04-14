from django.db import models
from django.contrib.auth.models import AbstractUser


class Hospital(models.Model):
    name = models.CharField("医院名称", max_length=254)
    address = models.CharField("地址", max_length=254, blank=True, null=True)
    manager = models.CharField("负责人", max_length=254, blank=True, null=True)
    phone = models.CharField("电话", max_length=20, blank=True, null=True)
    date_joined = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "医院"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class User(AbstractUser):
    """用户表

    已经包含了`username`, `password`, `first_name`, `last_name`,
    `email`, `is_staff`, `is_active`, `date_joined`

    """

    gender = models.CharField("性别", max_length=10, default="男")
    phone = models.CharField("电话", max_length=20, default="", blank=True)
    hospital = models.ForeignKey(
        "Hospital", verbose_name="所属医院", on_delete=models.CASCADE, blank=True, null=True
    )
    department = models.CharField("部门", max_length=254, default="", blank=True)

    ## Todo
    # AbstractUser类中包括 `groups` 字段，通过创建 Group来控制用户权限
    role = models.CharField("角色", max_length=10, default="3")

    class Meta:
        verbose_name = "用户"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.full_name

    @property
    def full_name(self):
        full_name = "%s%s" % (self.last_name, self.first_name)
        return full_name.strip()
