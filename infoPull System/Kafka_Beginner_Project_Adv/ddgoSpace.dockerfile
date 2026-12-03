# Use Confluent's base Kafka image
FROM confluentinc/cp-kafka:latest

# Install Zookeeper
#RUN apt-get update && \
#    apt-get install -y wget && \
#    wget -qO- https://apache.claz.org/zookeeper/zookeeper-3.8.1/apache-zookeeper-3.8.1-bin.tar.gz | tar xvz -C /opt && \
#    ln -s /opt/apache-zookeeper-3.8.1-bin /opt/zookeeper && \
#    apt-get clean && \
#    rm -rf /var/lib/apt/lists/*
RUN sudo docker exec -it --user=root your_container sh apk update && apk add -y build-essential python3 curl \ca-certificates && apk clean


# Set environment variables
ENV ZOOKEEPER_HOME=/opt/zookeeper
ENV PATH=$PATH:$ZOOKEEPER_HOME/bin

# Copy configuration files (ensure these files exist in your build context)
COPY zookeeper.properties /opt/zookeeper/conf/zookeeper.properties
COPY server.properties /etc/kafka/server.properties

# Expose ports
EXPOSE 2181 9092

# Start Zookeeper and Kafka
CMD ["/bin/bash", "-c", "/opt/zookeeper/bin/zkServer.sh start-foreground & /usr/bin/cp-kafka-server-start /etc/kafka/server.properties"]   