FROM apache/kafka

RUN sudo docker exec -it --user=root your_container sh apk update && apk add -y build-essential python3 curl \ca-certificates && apk clean
#CMD ["sudo docker exec -it --user=root your_container sh", "apk update && apk add -y build-essential python3 curl \\ca-certificates && apk clean"]


## Can set environ variables here



## Set working directory
WORKDIR /app


### Copy files from, to
#ARG src="Kafka_Beginner_Project_Adv/"

COPY . src

