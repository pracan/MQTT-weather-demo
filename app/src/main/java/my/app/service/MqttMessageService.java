package my.app.service;

import org.springframework.messaging.Message;
import org.springframework.messaging.MessageHandler;
import org.springframework.stereotype.Service;

import tools.jackson.databind.ObjectMapper;
import java.util.Map;

/* import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ConcurrentMap;
import java.util.ArrayList;
import java.util.List; */

import org.springframework.messaging.simp.SimpMessagingTemplate;
import org.springframework.beans.factory.annotation.Autowired;

@Service
public class MqttMessageService implements MessageHandler {

    /* private final List<Map<String, Object>> messages = new ArrayList<>();
    private final ConcurrentMap<String, List<Map<String, Object>>> sensorData = new ConcurrentHashMap<>();
    */
   
    @Autowired
    private SimpMessagingTemplate messagingTemplate;

    @Override
    public void handleMessage(Message<?> message) {
        System.out.println("Received message: " + message.getPayload());

        // Exemple de désérialisation du message (supposant que le payload est une chaîne JSON)
        try {
            String payload = message.getPayload().toString();
            ObjectMapper objectMapper = new ObjectMapper();
            Map<String, Object> messageMap = objectMapper.readValue(payload, Map.class);

            // Extrait les données du message
            String sensor = (String) messageMap.get("sensor");
            double value = (double) messageMap.get("value");
            String unit = (String) messageMap.get("unit");

            System.out.println("Sensor: " + sensor + ", Value: " + value + ", Unit: " + unit);

            // Stocke les données
            messageMap.put("timestamp", System.currentTimeMillis());
            /* messages.add(messageMap);

            // Stocke les données par capteur
            sensorData.computeIfAbsent(sensor, k -> new ArrayList<>()).add(messageMap);

            // Limite le nombre de messages pour éviter la surcharge mémoire
            if (messages.size() > 100) {
                messages.remove(0);
            }

            // Limite le nombre de messages par capteur
            sensorData.forEach((key, dataList) -> {
                if (dataList.size() > 100) {
                    dataList.remove(0);
                }
            });

            System.out.println("messages: " + messages.toString());
            System.out.println("getSensorData: " + getSensorData("temperature")); */

            messagingTemplate.convertAndSend("/topic/data", (Object) messageMap);
            messagingTemplate.convertAndSend("/topic/data/" + sensor, (Object) messageMap);

            // Ici, vous pouvez ajouter la logique pour mettre à jour vos graphiques
        } catch (Exception e) {
            System.err.println("Error processing message: " + e.getMessage());
        }
    }

    /* public List<Map<String, Object>> getMessages() {
        return messages;
    }

    public List<Map<String, Object>> getSensorData(String sensor) {
        return sensorData.getOrDefault(sensor, new ArrayList<>());
    } */
}
