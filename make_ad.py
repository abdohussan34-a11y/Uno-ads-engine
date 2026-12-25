# محرك اعلانات UNO
import os
IMAGE = "Assets/uno.jpg"
TEXT = "أونو برتقال - مذاق منعش وطاقة أكبر"
OUTPUT = "Export/uno_ad_1.mp4"
print("جاري انشاء الصوت...")
os.system(f'edge-tts --voice ar-SA-HamedNeural --file Assets/voice.mp3 --text "{TEXT}"')
print("جاري انشاء الفيديو...")
cmd = f'''ffmpeg -y -loop 1 -i {IMAGE} -i Assets/voice.mp3 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,zoompan=z='min(zoom+0.0008,1.2)':d=450:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920" -t 15 -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest {OUTPUT}'''
os.system(cmd)
print("تم! الفيديو جاهز")
