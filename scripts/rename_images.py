import os

image_dir = r"D:\project\Antigravity\IIYC_website\assets\images"

mapping = {
    "946872_0d42feab15224f659c03c03f97c4fa5b~mv2.jpeg": "hero-banner.jpg",
    "946872_7ea3801e2e9c45e69fef65d0fcb6e963~mv2.jpeg": "gita-revolution.jpg",
    "946872_5d9bbb7014a542efa168752254fb1603~mv2.jpeg": "bace-experience.jpg",
    "946872_156ba94287cf4b3eb8852837dc7133ae~mv2.jpeg": "chhatra-rishi.jpg",
    "946872_9e02900fddbd4e4ba872dddc1d6bd532~mv2.jpeg": "shreshtha-ca.jpg",
    "946872_2b61670483144f0590a99a2c8507fe1c~mv2.jpeg": "mba-preaching.jpg",
    "946872_1fa8d2b7343b43edaa877d062c2ec454~mv2.jpeg": "ethiccraft-movement.jpg",
    "946872_0d61eb81bb62425087ade91dd16935e4~mv2.jpeg": "hillside-group.jpg",
    "946872_acc964b0ecaa4fcebcb6dafc57aca57d~mv2.jpeg": "whatsapp-team.jpg",
    "946872_3b02ec2ee2cf40c6a855d935b3fbb4c8~mv2.png": "iskcon50-logo.png",
    "64a918_d9471de294d741f48b2e2b25d078e7a8~mv2.png": "iiyc-logo.png"
}

for old_name, new_name in mapping.items():
    old_path = os.path.join(image_dir, old_name)
    new_path = os.path.join(image_dir, new_name)
    if os.path.exists(old_path):
        print(f"Renaming {old_name} to {new_name}...")
        os.rename(old_path, new_path)
    else:
        print(f"Skipping {old_name} (not found)")
