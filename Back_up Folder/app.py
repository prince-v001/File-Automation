import streamlit as st
from pathlib import Path
import shutil
import os

user_path = st.text_input("Enter Path of folder :")
folder = user_path.replace("\\", "/")
source = Path(folder)
shutil.copytree(source , "Back_up Folder")
user = st.selectbox("Select Files To Organize(ex:Images , programming files , Audioetc.) :", ["Images", "Documents", "Audio", "Programming"])
rules = {
        "Document_Files" :[".txt" , ".doc" , ".pdf" , ".xlsx"],
            "Image_Files":[".png" , ".jpg" , ".jpeg" , ".gif"],
            "Audio_Files":[".mp3" , ".mp4"],
            "Programming_Files":[".py" , ".html" , ".java" , ".json"]
}
if not source.exists():
    st.error(f"{source} does not exist!")
for item in source.iterdir():
    if item.is_dir():
        continue
    if item.is_file():
        suffix = item.suffix.lower()
        if user == "Images":
                for l in rules["Image_Files"] :
                    if l.lower() == suffix:
                        category = "Image_Files"
                        target = source/category
                        target.mkdir(exist_ok = True)
                        item.rename(target/item.name) 
                        st.success(f"Files Organized Successfully in {category} folder")

        elif user == "Documents":
                        for l in rules["Document_Files"] :
                            if l.lower() == suffix:
                                category = "Document_Files"
                                target = source/category
                                target.mkdir(exist_ok = True)
                                item.rename(target/item.name) 
                                st.success(f"Files Organized Successfully in {category} folder")
        elif user  == "Audio":
                        for l in rules["Audio_Files"] :
                            if l.lower() == suffix:
                                category = "Audio_Files"
                                target = source/category
                                target.mkdir(exist_ok = True)
                                item.rename(target/item.name)
                                st.success(f"Files Organized Successfully in {category} folder")

        elif user == "Programming":
                        for l in rules["Programming_Files"] :
                            if l.lower() == suffix:
                                category = "Programming_Files"
                                target = source/category
                                target.mkdir(exist_ok = True)
                                item.rename(target/item.name)
                                st.success(f"Files Organized Successfully in {category} folder")
