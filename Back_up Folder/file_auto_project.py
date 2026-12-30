from pathlib import Path
import shutil
source = Path("random_files")
# shutil.copytree(source , "project")
user = input("Enter Files To Organize(ex:Images , programming files , Audioetc.) :").lower()
rules = {
    "Document_Files" :[".txt" , ".doc" , ".pdf" , ".xlsx"],
    "Image_Files":[".png" , ".jpg" , ".jpeg"],
    "Audio_Files":[""],
    "Programming_Files":[".py" , ".html" , ".java" , ".json"]
}
if not source.exists():
    raise NotADirectoryError(f"{source} doies not exist!")
for item in source.iterdir():
    if item.is_dir():
        continue
    if item.is_file():
        suffix = item.suffix.lower()
        if user in["img" , "images" , "image files"]:
                for l in rules["Image_Files"] :
                    if l.lower() == suffix:
                        category = "Image_Files"
                        target = source/category
                        target.mkdir(exist_ok = True)
                        item.rename(target/item.name) 

        elif user in["doc" , "document" , "document files"]:
                        for l in rules["Document_Files"] :
                            if l.lower() == suffix:
                                category = "Document_Files"
                                target = source/category
                                target.mkdir(exist_ok = True)
                                item.rename(target/item.name) 

        elif user in["audio files" , "audio" , "mp3 files" ]:
                        for l in rules["Audio_Files"] :
                            if l.lower() == suffix:
                                category = "Audio_Files"
                                target = source/category
                                target.mkdir(exist_ok = True)
                                item.rename(target/item.name)

        elif user in["code" , "programming" , "programming files"]:
                        for l in rules["Programming_Files"] :
                            if l.lower() == suffix:
                                category = "Programming_Files"
                                target = source/category
                                target.mkdir(exist_ok = True)
                                item.rename(target/item.name)
        else:
               print(f"You Entered Wrong File Type:{user} : PLease Re-Enter")
               break
print("Done")