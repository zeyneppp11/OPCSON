import sys
import time
from opcua import Client

# Buradaki fonksiyon tanımı önemli!
def setup_opcua_client():
    SERVER_URL = "opc.tcp://127.0.0.1:4841/freeopcua/server/"
    client = Client(SERVER_URL)
    try:
        client.connect()
        print(f"Sunucuya başarıyla bağlanıldı: {SERVER_URL}")
        return client
    except Exception as e:
        print(f"Bağlantı hatası: {e}")
        print("Lütfen sunucunun çalıştığından emin olun.")
        return None

if __name__ == "__main__":
    # Fonksiyon burada çağrılıyor
    client = setup_opcua_client()
    
    if client:
        try:
            # Namespace indeksini alın
            idx = client.get_namespace_index("http://examples.freeopcua.github.io")
            
            # Sunucunun Objects klasörünü alın
            objects_node = client.get_objects_node()
            
            # Objects altındaki tüm çocukları arayın
            children = objects_node.get_children()
            
            system_info_node = None
            for child in children:
                browse_name = child.get_browse_name().Name
                if browse_name == "SystemInfo":
                    system_info_node = child
                    break
            
            if system_info_node:
                print("SystemInfo klasörü başarıyla bulundu.")
                
                # SystemInfo klasörünün altındaki tüm değişkenleri okuyun
                tags_to_read = system_info_node.get_children()
                
                for tag_node in tags_to_read:
                    tag_name = tag_node.get_browse_name().Name
                    value = tag_node.get_value()
                    print(f"{tag_name} Değeri: {value}")
            else:
                print("Hata: Sunucuda 'SystemInfo' klasörü bulunamadı.")
                
        except Exception as e:
            print(f"Veri okuma hatası: {e}")
        finally:
            # Bağlantıyı kapatmadan önce kısa bir süre bekleme
            time.sleep(1) 
            client.disconnect()