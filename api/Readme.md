# API

```
超级管理员用户
admin
Oj>?1s-U&W_^9!hGlQf0TnQUvPN+y:~y
```



## 数据备份 fixtures

### 备份

```shell
docker run --net=containers_db -v $PWD/api/:/app/ --rm pumch/newborn python manage.py dumpdata > fixtures/data.json
```



### 恢复

```shell
docker run --net=containers_db -v $PWD/api/:/app/ --rm pumch/newborn python manage.py loaddata fixtures/2021-11-29
```





## 问题与解答

### docker容器中运行python时，时区不对。

描述：虽然挂在了`/etc/localtime`，在容器中输入`date`时间都没有问题，但是python中`datetime.now()`显示的还是UTC时间。

```
答：python的datetime是直接读取系统的`/usr/share/zoneinfo`中的时间信息，如果没有对应的时区信息，就还是显示的UTC时间，所以还需要拷贝一下时区的文件。在运行容器的时候挂在即可：
`-v /usr/share/zoneinfo:/usr/share/zoneinfo`
```

