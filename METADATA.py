from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
from pypdf import PdfReader
X=input("If you wanna extract metadata from an image, press 1 then enter, if you wanna extract metadata from a pdf, press 2 then enter : ")
def extract_image_metadata(image_path):
    try:
        image = Image.open(image_path)
        exif_data = image.getexif()
        
        has_gps = False  
        
        for tag_id, value in exif_data.items():
            tag_name = TAGS.get(tag_id, tag_id)
            
            
            if tag_name == "GPSInfo":
                has_gps = True  
                print("[-] Found GPS Info block!")
                
                try:
                    
                    gps_data = exif_data.get_ifd(tag_id)
                    for gps_tag_id, gps_val in gps_data.items():
                        gps_tag_name = GPSTAGS.get(gps_tag_id, gps_tag_id)
                        print(f"    {gps_tag_name}: {gps_val}")
                except Exception as gps_err:
                    print(f"    [!] Could not parse GPS sub-table: {gps_err}")
            else:
                print(f"{tag_name}: {value}")
                
        if not has_gps:
            print("\n[-] No GPS geolocation data found in this image.")
            
    except Exception as e:
        print(f"[!] Error extracting metadata from image: {e}")
def extract_pdf_metadata(pdf_path):
    try:
        reader = PdfReader(pdf_path)
        metadata = reader.metadata
        
        if metadata:
            for key, value in metadata.items():
                print(f"{key}: {value}")
        else:
            print("[-] No metadata found in this PDF.")
            
    except Exception as e:
        print(f"[!] Error extracting metadata from PDF: {e}")
if X=='1':
    image_path = input("Move the image to the same folder with this file; Enter the path to the image file: ")
    extract_image_metadata(image_path)
elif X=='2':
    pdf_path = input("Move the pdf to the same folder with this file; Enter the path to the PDF file: ")
    extract_pdf_metadata(pdf_path)
