# user-api
Практическое задание по Kubernetes — взять Flask приложение с намеренными ошибками, исправить их, упаковать в Docker и задеплоить в Kubernetes кластер с полным набором манифестов.

Что мы сделали
1. Нашли и исправили ошибки:

app Flask(_name_) → app = Flask(__name__) в app.py
"_main_" → "__main__" в app.py
ginicorn → gunicorn в Dockerfile
2. Разобрали и задеплоили Kubernetes манифесты:

namespace.yaml — изоляция ресурсов
configmap.yaml — несекретная конфигурация
secret.yaml — чувствительные данные
deployment.yaml — 2 реплики с пробами и resource limits
service.yaml — NodePort для доступа снаружи
ingress.yaml — домен user-api.local
3. Прошли полный цикл:

Собрали образ внутри Minikube
Задеплоили, поймали ошибку (старый образ), пересобрали
Открыли API через браузер по домену
