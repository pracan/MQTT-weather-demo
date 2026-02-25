# =========================
# Build stage
# =========================
FROM maven:3-eclipse-temurin-21-alpine AS build

WORKDIR /build

# Copy pom first for dependency caching
COPY pom.xml .
RUN mvn dependency:go-offline

# Copy sources
COPY src ./src

# Build the application
# '-DskipTests' compile les tests mais ne les execute pas, mieux vaut executer les tests avant ou ailleurs, 'clean' permet d'eviter les résidus d'anciens builds, '-DfinalName=app.jar' en théorie force le nom mais le pom finalName l'override
RUN mvn clean package

# =========================
# Runtime stage
# =========================
FROM eclipse-temurin:21-jre-alpine AS run

RUN addgroup -S spring && adduser -S spring -G spring
WORKDIR /app

# Copy the built JAR
COPY --from=build /build/target/mqtt-weather-subscriber.jar app.jar

USER spring

# Run the app
ENTRYPOINT ["java", "-jar", "app.jar"]