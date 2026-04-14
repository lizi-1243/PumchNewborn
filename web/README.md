# 协和新生儿信息采集分析系统WEB

## 构建

环境要求：

- Node.js: v16.13.0
- yarn: v1.22.17

### 开发环境

```bash
# 安装依赖
$ yarn install

# 在 localhost:3000 进行热重载服务
$ yarn dev

# 为生产模式构建和启动服务器
$ yarn build
$ yarn start

# 生成静态项目
$ yarn generate
```



### 生产环境

```shell
# 克隆仓库
git clone https://repo.hh2dd.com/bigc/PumchNewbornWeb.git web

# 安装、更新依赖
docker run -v $PWD/web/:/web/ -w /web --rm node:16-alpine yarn install

# 构建
docker run -v $PWD/web/:/web/ -w /web --rm node:16-alpine yarn build

# 运行
docker run -d -v $PWD/web/:/web/ -w /web node:16-alpine yarn start
```

