import customtkinter as ctk
from tkinter import filedialog
import cv2
from PIL import Image, ImageTk
from database.history import add_history, get_history
# from documents.pdf_generator import generate_pdf

from image_processing.operations import (
    rotate_image,
    resize_image,
    flip_image
)
from image_processing.filters import (
    grayscale_image,
    adjust_brightness,
    adjust_contrast,
    blur_image,

    edge_detection
)

def start_application():

    app = ctk.CTk()

    app.title("Image Studio")
    app.geometry("1100x700")

    # =========================
    # TITLE
    # =========================

    title = ctk.CTkLabel(
        app,
        text="IMAGE STUDIO",
        font=("Arial", 24, "bold")
    )

    title.pack(pady=15)

    # =========================
    # MAIN FRAME
    # =========================

    main_frame = ctk.CTkFrame(app)

    main_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    # =========================
    # LEFT TOOL PANEL
    # =========================

    tool_frame = ctk.CTkFrame(
        main_frame,
        width=220
    )

    tool_frame.pack(
        side="left",
        fill="y",
        padx=10,
        pady=10
    )

    tool_frame.pack_propagate(False)

    tools_title = ctk.CTkLabel(
        tool_frame,
        text="IMAGE TOOLS",
        font=("Arial", 16, "bold")
    )

    tools_title.pack(pady=20)
    # =========================
    # RIGHT INFORMATION PANEL
    # =========================

    info_frame = ctk.CTkFrame(
        main_frame,
        width=250,
        fg_color=tool_frame.cget("fg_color")
    )

    info_frame.pack(
        side="right",
        fill="y",
        padx=10,
        pady=10
    )

    info_frame.pack_propagate(False)

    info_title = ctk.CTkLabel(
        info_frame,
        text="INFORMATION",
        font=("Arial", 18, "bold")
    )

    info_title.pack(
        pady=20
    )
    info_label = ctk.CTkLabel(
        info_frame,
        text="No image information",
        font=("Arial", 15),
        justify="left"
    )

    info_label.pack(
        anchor="w",
        padx=20,
        pady=20
    )
    history_title = ctk.CTkLabel(
        info_frame,
        text="HISTORY",
        font=("Arial", 18, "bold")
    )

    history_title.pack(
        pady=(30, 10)
    )

    history_label = ctk.CTkLabel(
        info_frame,
        text="No history available",
        font=("Arial", 14),
        justify="left"
    )

    history_label.pack(
        anchor="w",
        padx=20,
        pady=10
    )
    # =========================
    # PREVIEW AREA
    # =========================

    preview_frame = ctk.CTkFrame(main_frame)

    preview_frame.pack(
        side="right",
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    image_label = ctk.CTkLabel(
        preview_frame,
        text="No Image Selected"
    )

    image_label.pack(expand=True)

    # =========================
    # CURRENT IMAGE
    # =========================

    current_image = None

    # =========================
    # DISPLAY IMAGE
    # =========================

    def display_image(image):

        rgb_image = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2RGB
        )

        pil_image = Image.fromarray(rgb_image)

        pil_image.thumbnail((750, 550))

        photo = ImageTk.PhotoImage(pil_image)

        image_label.configure(
            image=photo,
            text=""
        )

        image_label.image = photo

    # =========================
    # OPEN IMAGE
    # =========================

    def open_image():

        nonlocal current_image

        file_path = filedialog.askopenfilename(
            filetypes=[
                (
                    "Image Files",
                    "*.jpg *.jpeg *.png *.bmp"
                )
            ]
        )

        if file_path:

            current_image = cv2.imread(file_path)

            display_image(current_image)

    # =========================
    # ROTATE
    # =========================

    def rotate():

        nonlocal current_image

        if current_image is None:
            return

        current_image = rotate_image(
            current_image,
            90
        )

        display_image(current_image)
        add_history("Rotate")
    # =========================
    # RESIZE
    # =========================

    def resize():

        nonlocal current_image

        if current_image is None:
            return

        resize_window = ctk.CTkToplevel(app)

        resize_window.title("Resize Image")
        resize_window.geometry("350x250")

        width_label = ctk.CTkLabel(
            resize_window,
            text="Width"
        )

        width_label.pack(pady=(20, 5))

        width_entry = ctk.CTkEntry(
            resize_window,
            placeholder_text="Enter width"
        )

        width_entry.pack()

        height_label = ctk.CTkLabel(
            resize_window,
            text="Height"
        )

        height_label.pack(pady=(10, 5))

        height_entry = ctk.CTkEntry(
            resize_window,
            placeholder_text="Enter height"
        )

        height_entry.pack()
      
        def apply_resize():

            nonlocal current_image

            width = int(width_entry.get())
            height = int(height_entry.get())

            current_image = resize_image(
                current_image,
                width,
                height
            )

            display_image(current_image)
            add_history("Resize")
            resize_window.destroy()

        apply_button = ctk.CTkButton(
            resize_window,
            text="Apply",
            command=apply_resize
        )

        apply_button.pack(pady=20)
        popup.destroy()

    # =========================
    # FLIP
    # =========================

    def flip():

        nonlocal current_image

        if current_image is None:
            return

        flip_window = ctk.CTkToplevel(app)

        flip_window.title("Flip Image")
        flip_window.geometry("300x250")

        title = ctk.CTkLabel(
            flip_window,
            text="Choose Flip Direction",
            font=("Arial", 16, "bold")
        )

        title.pack(pady=20)
        

        def horizontal_flip():

            nonlocal current_image

            current_image = flip_image(
                current_image,
                "horizontal"
            )

            display_image(current_image)
            add_history("Flip")
            flip_window.destroy()

        def vertical_flip():

            nonlocal current_image

            current_image = flip_image(
                current_image,
                "vertical"
            )

            display_image(current_image)

            flip_window.destroy()

        horizontal_button = ctk.CTkButton(
            flip_window,
            text="Horizontal",
            command=horizontal_flip
        )

        horizontal_button.pack(pady=10)

        vertical_button = ctk.CTkButton(
            flip_window,
            text="Vertical",
            command=vertical_flip
        )

        vertical_button.pack(pady=10)
        popup.destroy()
    # ================================
    # image info
    def image_info():

        if current_image is None:
            return

        height, width = current_image.shape[:2]

        if len(current_image.shape) == 2:
            channels = 1
        else:
            channels = current_image.shape[2]

        info = (
            f"Dimensions: {width} * {height} px\n\n"
            # f"Channels: {channels}\n\n"
            f"Color Mode: {'Grayscale' if channels == 1 else 'Color'}"
        )
        info_label.configure(
        text=info
        )
    # =============================
    def show_history():

        history = get_history()

        if not history:
            info_label.configure(
                text="No history available"
            )
            return

        history_text = "HISTORY\n\n"

        for item in history:
            history_text += f"• {item[0]}\n"

        history_label.configure(
            text=history_text
        )

    # def generate_pdf_report():

    #     if current_image is None:
    #         return

    #     height, width = current_image.shape[:2]

    #     if len(current_image.shape) == 2:
    #         channels = 1
    #     else:
    #         channels = current_image.shape[2]

    #     history = get_history()

    #     file_path = filedialog.asksaveasfilename(
    #         defaultextension=".pdf",
    #         filetypes=[
    #             ("PDF Files", "*.pdf")
    #         ]
    #     )

    #     if not file_path:
    #         return
    #     generate_pdf(
    #         file_path,
    #         width,
    #         height,
    #         channels,
    #         history
    #     )
    # ------------------------
    # grayscale 
    # ------------------------
    def grayscale():

        nonlocal current_image

        if current_image is None:
            return

        current_image = grayscale_image(
            current_image
        )

        display_image(current_image)
        add_history("Grayscale")
    # --------------------------
    # brightness 
    # ---------------------------
    def brightness():

        nonlocal current_image

        if current_image is None:
            return

        brightness_window = ctk.CTkToplevel(app)

        brightness_window.title("Adjust Brightness")
        brightness_window.geometry("300x200")

        value_entry = ctk.CTkEntry(
            brightness_window,
            placeholder_text="Enter value (-100 to 100)"
        )

        value_entry.pack(pady=30)
        

        def apply_brightness():

            nonlocal current_image

            value = int(value_entry.get())

            current_image = adjust_brightness(
                current_image,
                value
            )

            display_image(current_image)
            add_history("Brightness")
            brightness_window.destroy()

        apply_button = ctk.CTkButton(
            brightness_window,
            text="Apply",
            command=apply_brightness
        )

        apply_button.pack()
        popup.destroy()
    # ------------------------
    # contrast 
    # -------------------------
    def contrast():

        nonlocal current_image

        if current_image is None:
            return

        contrast_window = ctk.CTkToplevel(app)

        contrast_window.title("Adjust Contrast")
        contrast_window.geometry("300x200")

        value_entry = ctk.CTkEntry(
            contrast_window,
            placeholder_text="Enter value (0.5 - 3)"
        )

        value_entry.pack(pady=30)

        def apply_contrast():

            nonlocal current_image

            value = float(value_entry.get())

            current_image = adjust_contrast(
                current_image,
                value
            )

            display_image(current_image)
            add_history("Contrast")
            contrast_window.destroy()

        apply_button = ctk.CTkButton(
            contrast_window,
            text="Apply",
            command=apply_contrast
        )

        apply_button.pack(pady=10)
        popup.destroy()
    # -------------------------
    # edge_detection
    # -----------------------------
    def edge():

        nonlocal current_image

        if current_image is None:
            return

        current_image = edge_detection(
            current_image
        )

        display_image(current_image)
        add_history("Edge Detection")
    # ============================
    def save_image():

        if current_image is None:
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            filetypes=[
                ("JPEG Image", "*.jpg"),
                ("PNG Image", "*.png")
            ]
        )

        if file_path:
            cv2.imwrite(
                file_path,
                current_image
            )
    # -----------------------
    def blur():

        nonlocal current_image

        if current_image is None:
            return

        current_image = blur_image(
            current_image
        )

        display_image(current_image)
        add_history("Blur")
    # =========================
    # BUTTONS
    # =========================

    open_button = ctk.CTkButton(
        tool_frame,
        text="Open Image",
        command=open_image
    )
    open_button.pack(
        fill="x",
        padx=20,
        pady=8
    )
    
    transform_label = ctk.CTkLabel(
        tool_frame,
        text="TRANSFORM",
        font=("Arial", 15, "bold")
    )

    transform_label.pack(
        pady=(20, 8)
    )
    resize_button = ctk.CTkButton(
        tool_frame,
        text="Resize",
        command=resize
    )
    resize_button.pack(
        fill="x",
        padx=20,
        pady=8
    )

    rotate_button = ctk.CTkButton(
        tool_frame,
        text="Rotate 90°",
        command=rotate
    )
    rotate_button.pack(
        fill="x",
        padx=20,
        pady=8
    )

    flip_button = ctk.CTkButton(
        tool_frame,
        text="Flip",
        command=flip
    )
    flip_button.pack(
        fill="x",
        padx=20,
        pady=8
    )

    filters_label = ctk.CTkLabel(
        tool_frame,
        text="FILTERS",
        font=("Arial", 15, "bold")
    )
    filters_label.pack(
        pady=(20, 8)
    )

    grayscale_button = ctk.CTkButton(
        tool_frame,
        text="Grayscale",
        command=grayscale
    )
    grayscale_button.pack(
        fill="x",
        padx=20,
        pady=8
    )

    brightness_button = ctk.CTkButton(
        tool_frame,
        text="Brightness",
        command=brightness
    )
    brightness_button.pack(
        fill="x",
        padx=20,
        pady=8
    )
    
    contrast_button = ctk.CTkButton(
        tool_frame,
        text="Contrast",
        command=contrast
    )
    contrast_button.pack(
        fill="x",
        padx=20,
        pady=8
    )
    
    blur_button = ctk.CTkButton(
        tool_frame,
        text="Blur",
        command=blur
    )

    blur_button.pack(
        fill="x",
        padx=20,
        pady=8
    )

    edge_button = ctk.CTkButton(
        tool_frame,
        text="Edge Detection",
        command=edge
    )

    edge_button.pack(
        fill="x",
        padx=20,
        pady=8
    )

    blur_button = ctk.CTkButton(
        tool_frame,
        text="Blur",
        command=blur
    )

    blur_button.pack(
        fill="x",
        padx=20,
        pady=8
    )

        # =========================
    # BOTTOM BAR
    # =========================

    bottom_frame = ctk.CTkFrame(app)

    bottom_frame.pack(
        fill="x",
        padx=20,
        pady=(0, 15)
    )

    save_button = ctk.CTkButton(
        bottom_frame,
        text="Save Image",
        command=save_image
    )

    save_button.pack(
        side="left",
        expand=True,
        padx=10,
        pady=10
    )
    info_button = ctk.CTkButton(
        bottom_frame,
        text="Image Info",
        command=image_info
    )

    info_button.pack(
        side="left",
        expand=True,
        padx=10,
        pady=10
    )
    history_button = ctk.CTkButton(
    bottom_frame,
    text="History",
    command=show_history
    )

    history_button.pack(
        side="left",
        expand=True,
        padx=10,
        pady=10
    )

    # pdf_button = ctk.CTkButton(
    #     bottom_frame,
    #     text="Generate PDF",
    #     command=generate_pdf_report
    # )

    # pdf_button.pack(
    #     side="left",
    #     expand=True,
    #     padx=10,
    #     pady=10
    # )
    # =========================
    # START APPLICATION
    # =========================

    app.mainloop()