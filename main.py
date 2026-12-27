# Python app to compress files into a .zip file
# Created by: Jeffrey L Meyer, BS

import FreeSimpleGUI as sg
import zip_creator

# App Icon from: https://www.flaticon.com/free-icons/files-and-folders
# Files and folders icons created by Shuvo.Das - Flaticon
#

label1 = sg.Text("Select Files To zip")
input1 = sg.Input()
choose_button1 = sg.FilesBrowse("Select",key="Files")

label2 = sg.Text("Select destination file")
input2 = sg.Input()
choose_button2 = sg.FileSaveAs( "Select",key="OutputFolder")

compress_button = sg.Button("Compress Files",key="Compress")
output_label = sg.Text("",key="Output")

window = sg.Window("File Zipper",
                   use_custom_titlebar=True,
                   titlebar_icon="zip.png",
                   layout=[
                        [label1,input1,choose_button1],
                        [label2,input2,choose_button2],
                        [compress_button,output_label]
                    ]
                )

while True:
    event, values = window.read()
    match event:
        case "Compress":
            try:
                filepaths = values["Files"].split(";")
            except ValueError:
                filepaths = []

            try:
                folder = values["OutputFolder"]
            except KeyError:
                folder = ""
            zip_creator.make_archive(filepaths,folder)
            window["Output"].update(value="Compression completed...",visible=True)

        case sg.WIN_CLOSED:
            break



window.close()
