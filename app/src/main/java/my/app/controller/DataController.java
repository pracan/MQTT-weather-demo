package my.app.controller;

import my.app.service.MqttMessageService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;
import java.util.List;
import java.util.Map;

@RestController
public class DataController {

    @Autowired
    private MqttMessageService mqttMessageService;

    /* @GetMapping("/data")
    public List<Map<String, Object>> getAllData() {
        return mqttMessageService.getMessages();
    }

    @GetMapping("/data/{sensor}")
    public List<Map<String, Object>> getSensorData(@PathVariable String sensor) {
        return mqttMessageService.getSensorData(sensor);
    } */
}
