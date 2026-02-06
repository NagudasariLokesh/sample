from PIL import Image
import os

# Paths
members_dir = r"D:\aik\aikaryashala.github.io\images\members"
logo_path = r"D:\aik\aikaryashala.github.io\images\logo transparent.png"

# Get all English member images
member_files = [f for f in os.listdir(members_dir) if f.startswith('em') and f.endswith('.jpeg')]

# Load the logo
logo = Image.open(logo_path).convert("RGBA")

for member_file in member_files:
    try:
        # Load the member card image
        img_path = os.path.join(members_dir, member_file)
        img = Image.open(img_path).convert("RGB")
        
        width, height = img.size
        
        # The black section is roughly the top 300 pixels (adjust if needed)
        # We'll replace it with white
        for y in range(300):  # Top 300 pixels
            for x in range(width):
                img.putpixel((x, y), (255, 255, 255))  # White
        
        # Now overlay the logo on top
        # Resize logo to fit nicely in the top section
        logo_width = int(width * 0.8)  # 80% of card width
        logo_height = int(logo.height * (logo_width / logo.width))
        logo_resized = logo.resize((logo_width, logo_height), Image.Resampling.LANCZOS)
        
        # Calculate position to center the logo
        logo_x = (width - logo_width) // 2
        logo_y = 50  # 50 pixels from top
        
        # Convert img to RGBA for pasting with alpha
        img = img.convert("RGBA")
        img.paste(logo_resized, (logo_x, logo_y), logo_resized)
        
        # Convert back to RGB and save
        img = img.convert("RGB")
        img.save(img_path, "JPEG", quality=95)
        
        print(f"Processed: {member_file}")
    except Exception as e:
        print(f"Error processing {member_file}: {e}")

print("All English member images processed!")
