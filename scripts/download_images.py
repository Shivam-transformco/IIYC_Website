import os
import requests

urls = [
    "https://iiycofficial5.wixsite.com/media/emptystate.85a4add5.svg",
    "https://static.wixstatic.com/media/64a918_8f522ffdce4e48b09136b1486bb2822a~mv2.png",
    "https://static.wixstatic.com/media/64a918_d9471de294d741f48b2e2b25d078e7a8~mv2.png",
    "https://static.wixstatic.com/media/946872_0d42feab15224f659c03c03f97c4fa5b~mv2.jpeg",
    "https://static.wixstatic.com/media/946872_0d61eb81bb62425087ade91dd16935e4~mv2.jpeg",
    "https://static.wixstatic.com/media/946872_156ba94287cf4b3eb8852837dc7133ae~mv2.jpeg",
    "https://static.wixstatic.com/media/946872_1c4ee597e4b34b2fb062beb29e6e1634~mv2.avif",
    "https://static.wixstatic.com/media/946872_1fa8d2b7343b43edaa877d062c2ec454~mv2.jpeg",
    "https://static.wixstatic.com/media/946872_2396e2511b344f04b4fb15ea7e40bab7~mv2.jpeg",
    "https://static.wixstatic.com/media/946872_2b61670483144f0590a99a2c8507fe1c~mv2.jpeg",
    "https://static.wixstatic.com/media/946872_3b02ec2ee2cf40c6a855d935b3fbb4c8~mv2.png",
    "https://static.wixstatic.com/media/946872_4a5b598f9f334166a89eb40fd734349a~mv2.png",
    "https://static.wixstatic.com/media/946872_51f0a833369e4fb09992a44ae8374490~mv2.png",
    "https://static.wixstatic.com/media/946872_5d9bbb7014a542efa168752254fb1603~mv2.jpeg",
    "https://static.wixstatic.com/media/946872_7ea3801e2e9c45e69fef65d0fcb6e963~mv2.jpeg",
    "https://static.wixstatic.com/media/946872_9e02900fddbd4e4ba872dddc1d6bd532~mv2.jpeg",
    "https://static.wixstatic.com/media/946872_acc964b0ecaa4fcebcb6dafc57aca57d~mv2.jpeg",
    "https://static.wixstatic.com/media/946872_be3c243ef63e43b59d1c9db9efd49fbb~mv2.png",
    "https://static.wixstatic.com/media/946872_e3d087ecf0fd4068a6d455c9e1af741f~mv2.png",
    "https://static.wixstatic.com/media/946872_e53cc3b272e24abc87f69441eed0e230~mv2.jpeg"
]

target_dir = r"D:\project\Antigravity\IIYC_website\assets\images"
if not os.path.exists(target_dir):
    os.makedirs(target_dir)

for url in urls:
    try:
        filename = url.split('/')[-1]
        # Clean up wix filename (removes ~mv2 etc if needed, but keeping for now)
        filepath = os.path.join(target_dir, filename)
        print(f"Downloading {url} to {filepath}...")
        response = requests.get(url, stream=True, timeout=10)
        if response.status_code == 200:
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
        else:
            print(f"Failed to download {url}: Status {response.status_code}")
    except Exception as e:
        print(f"Error downloading {url}: {e}")
