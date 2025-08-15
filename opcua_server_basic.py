from opcua import Server
from opcua import ua
import time
import logging
import random

# Log ayarları
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("OPCUA Server")

def setup_opcua_server():
    server = Server()
    ##server.set_endpoint("opc.tcp://0.0.0.0:5000/freeopcua/server/")
    server.set_endpoint("opc.tcp://0.0.0.0:4841/freeopcua/server/")
    
    uri = "http://examples.freeopcua.github.io"
    idx = server.register_namespace(uri)

    objects = server.get_objects_node()
    system_info = objects.add_folder(idx, "SystemInfo")
    
    
    # Tag konfigürasyonu
    tags_config = {
        "CPU_Usage": (0.0, ua.VariantType.Float),
        "Memory_Usage": (0, ua.VariantType.UInt16),
        "System_Status": ("Idle", ua.VariantType.String),
        "Emergency_Stop": (False, ua.VariantType.Boolean)
    }

    # Tag'leri oluştur
    tags = {}
    for name, (default_val, var_type) in tags_config.items():
        var = system_info.add_variable(idx, name, default_val, var_type)
        var.set_writable()
        tags[name] = var
        logger.info(f"Tag oluşturuldu: {name}")
    
    return server, tags

if __name__ == "__main__":
    server, tags = setup_opcua_server()
    try:
        server.start()
        logger.info("Sunucu başlatıldı: opc.tcp://0.0.0.0:4841")
        
        # Veri güncelleme döngüsü
        while True:
            tags["CPU_Usage"].set_value(random.uniform(0.0, 100.0))
            tags["Memory_Usage"].set_value(random.randint(0, 100))
            tags["System_Status"].set_value(random.choice(["Running", "Idle", "Error"]))
            tags["Emergency_Stop"].set_value(random.random() > 0.95)
            time.sleep(2)
            
    except KeyboardInterrupt:
        logger.info("Sunucu durduruluyor...")
    finally:
        server.stop()