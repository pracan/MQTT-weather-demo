# MQTT-weather-demo
Docker-compose based app for MQTT sensor and Spring Boot backend demo

This is a MQTT + Spring boot demo that includes a real data extrapolation program, a fake temperature captor in Python, a MQTT broker and a Spring boot app that displays the data. 

## Usage

[Docker](https://www.docker.com/) must be installed to run this program. Once Docker has been set up correctly do as follows :

    git clone https://github.com/pracan/MQTT-weather-demo
    cd ./capteurs/
    docker compose up --build

You can now press `d` to detach and in your browser (depending on your docker configuration) you should find the app at :

    http://localhost:8080/index.html

Remember to stop and delete the containers and volumes, manually remove images when you stop using it :

    docker-compose rm -fsv
    
### Passwords and Environment values

This program is intended to be used as a demo only and as such provides ready to use passwords, but you can generate your own using env_generator and edit the passwords accordingly.

## License

The license is shamelessly stolen from [https://github.com/mrusme/zeit] and intended to be as legally blurry and annoying as possible