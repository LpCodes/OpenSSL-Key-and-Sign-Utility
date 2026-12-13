import os
import subprocess
import customtkinter as ctk
from tkinter import filedialog, messagebox

# Set up CustomTkinter appearance
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

# Function to generate keys
def generate_keys(private_key_dir, public_key_dir):
    try:
        if not private_key_dir or not public_key_dir:
            return "Please select both private and public key directories."
        os.makedirs(private_key_dir, exist_ok=True)
        os.makedirs(public_key_dir, exist_ok=True)
        
        private_key_file = os.path.join(private_key_dir, "private_key.pem")
        public_key_file = os.path.join(public_key_dir, "public_key.pem")
        
        subprocess.run(
            ["openssl", "genpkey", "-algorithm", "RSA", "-out", private_key_file],
            check=True,
            capture_output=True,
            text=True
        )
        subprocess.run(
            [
                "openssl",
                "pkey",
                "-in",
                private_key_file,
                "-pubout",
                "-out",
                public_key_file,
            ],
            check=True,
            capture_output=True,
            text=True
        )
        return True
    except subprocess.CalledProcessError as e:
        return e.stderr.strip() if e.stderr else str(e)
    except Exception as e:
        return str(e)


# Function to sign a file
def sign_file(file_to_sign, signature_file, private_key_file):
    try:
        if not file_to_sign or not signature_file or not private_key_file:
            return "Please fill in all file paths and select a private key."
        subprocess.run(
            [
                "openssl",
                "dgst",
                "-sha256",
                "-sign",
                private_key_file,
                "-out",
                signature_file,
                file_to_sign,
            ],
            check=True,
            capture_output=True,
            text=True
        )
        return True
    except subprocess.CalledProcessError as e:
        return e.stderr.strip() if e.stderr else str(e)
    except Exception as e:
        return str(e)


# Function to verify a signature
def verify_signature(public_key_file, signature_file_to_verify, file_to_verify):
    try:
        if not public_key_file or not signature_file_to_verify or not file_to_verify:
            return "Please provide the public key, signature file, and file to verify."
        result = subprocess.run(
            [
                "openssl",
                "dgst",
                "-sha256",
                "-verify",
                public_key_file,
                "-signature",
                signature_file_to_verify,
                file_to_verify,
            ],
            capture_output=True,
            check=True,
            text=True
        )
        return result.returncode == 0
    except subprocess.CalledProcessError:
        return False
    except Exception:
        return False


# Main App Window
app = ctk.CTk()
app.title("OpenSSL Key & Sign Utility")
app.geometry("750x620")
app.minsize(700, 580)

# App Header / Description
title_label = ctk.CTkLabel(app, text="OpenSSL Key & Sign Utility", font=ctk.CTkFont(size=22, weight="bold"))
title_label.pack(padx=20, pady=(15, 5))

subtitle_label = ctk.CTkLabel(app, text="Securely generate RSA key pairs, digitally sign assets, and verify cryptographic authenticity.", font=ctk.CTkFont(size=12), text_color=("gray10", "gray70"))
subtitle_label.pack(padx=20, pady=(0, 15))

# Tab View
tabview = ctk.CTkTabview(app, width=710, height=480)
tabview.pack(padx=20, pady=(0, 20), fill="both", expand=True)

tab_keys = tabview.add("1. Key Generation")
tab_sign = tabview.add("2. File Signing")
tab_verify = tabview.add("3. Verification")

# --- Tab 1: Key Generation ---
lbl_key_desc = ctk.CTkLabel(tab_keys, text="Generate an RSA private and public key pair using OpenSSL.", font=ctk.CTkFont(size=13))
lbl_key_desc.pack(anchor="w", padx=20, pady=(15, 10))

# Private Key Dir
frame_priv_dir = ctk.CTkFrame(tab_keys, fg_color="transparent")
frame_priv_dir.pack(fill="x", padx=20, pady=8)
lbl_priv = ctk.CTkLabel(frame_priv_dir, text="Private Key Folder:", width=140, anchor="w")
lbl_priv.pack(side="left")
entry_priv_dir = ctk.CTkEntry(frame_priv_dir, placeholder_text="Select destination folder...", width=380)
entry_priv_dir.pack(side="left", padx=10)
def browse_priv_dir():
    dir_path = filedialog.askdirectory()
    if dir_path:
        entry_priv_dir.delete(0, "end")
        entry_priv_dir.insert(0, dir_path)
btn_browse_priv = ctk.CTkButton(frame_priv_dir, text="Browse", width=90, command=browse_priv_dir)
btn_browse_priv.pack(side="left")

# Public Key Dir
frame_pub_dir = ctk.CTkFrame(tab_keys, fg_color="transparent")
frame_pub_dir.pack(fill="x", padx=20, pady=8)
lbl_pub = ctk.CTkLabel(frame_pub_dir, text="Public Key Folder:", width=140, anchor="w")
lbl_pub.pack(side="left")
entry_pub_dir = ctk.CTkEntry(frame_pub_dir, placeholder_text="Select destination folder...", width=380)
entry_pub_dir.pack(side="left", padx=10)
def browse_pub_dir():
    dir_path = filedialog.askdirectory()
    if dir_path:
        entry_pub_dir.delete(0, "end")
        entry_pub_dir.insert(0, dir_path)
btn_browse_pub = ctk.CTkButton(frame_pub_dir, text="Browse", width=90, command=browse_pub_dir)
btn_browse_pub.pack(side="left")

def on_generate():
    priv_dir = entry_priv_dir.get()
    pub_dir = entry_pub_dir.get()
    res = generate_keys(priv_dir, pub_dir)
    if res is True:
        messagebox.showinfo("Success", "RSA Key Pair generated successfully!\n\nSaved as:\n- private_key.pem\n- public_key.pem")
    else:
        messagebox.showerror("Error", f"Failed to generate keys:\n{res}")

btn_gen = ctk.CTkButton(tab_keys, text="Generate RSA Keys", command=on_generate, fg_color="#2b8a3e", hover_color="#2b8a3e", height=38, font=ctk.CTkFont(size=14, weight="bold"))
btn_gen.pack(anchor="center", pady=30)


# --- Tab 2: File Signing ---
lbl_sign_desc = ctk.CTkLabel(tab_sign, text="Sign any file using a private RSA key with SHA-256.", font=ctk.CTkFont(size=13))
lbl_sign_desc.pack(anchor="w", padx=20, pady=(15, 10))

# File to Sign
frame_file_sign = ctk.CTkFrame(tab_sign, fg_color="transparent")
frame_file_sign.pack(fill="x", padx=20, pady=8)
lbl_fs = ctk.CTkLabel(frame_file_sign, text="File to Sign:", width=140, anchor="w")
lbl_fs.pack(side="left")
entry_file_sign = ctk.CTkEntry(frame_file_sign, placeholder_text="Select file to sign...", width=380)
entry_file_sign.pack(side="left", padx=10)
def browse_file_sign():
    f_path = filedialog.askopenfilename()
    if f_path:
        entry_file_sign.delete(0, "end")
        entry_file_sign.insert(0, f_path)
btn_browse_fs = ctk.CTkButton(frame_file_sign, text="Browse", width=90, command=browse_file_sign)
btn_browse_fs.pack(side="left")

# Private Key File
frame_priv_key_file = ctk.CTkFrame(tab_sign, fg_color="transparent")
frame_priv_key_file.pack(fill="x", padx=20, pady=8)
lbl_pkf = ctk.CTkLabel(frame_priv_key_file, text="Private Key File:", width=140, anchor="w")
lbl_pkf.pack(side="left")
entry_priv_key_file = ctk.CTkEntry(frame_priv_key_file, placeholder_text="Select private_key.pem...", width=380)
entry_priv_key_file.pack(side="left", padx=10)
def browse_priv_key_file():
    f_path = filedialog.askopenfilename(filetypes=[("PEM files", "*.pem"), ("All files", "*.*")])
    if f_path:
        entry_priv_key_file.delete(0, "end")
        entry_priv_key_file.insert(0, f_path)
btn_browse_pkf = ctk.CTkButton(frame_priv_key_file, text="Browse", width=90, command=browse_priv_key_file)
btn_browse_pkf.pack(side="left")

# Signature Output File
frame_sig_out = ctk.CTkFrame(tab_sign, fg_color="transparent")
frame_sig_out.pack(fill="x", padx=20, pady=8)
lbl_so = ctk.CTkLabel(frame_sig_out, text="Save Signature As:", width=140, anchor="w")
lbl_so.pack(side="left")
entry_sig_out = ctk.CTkEntry(frame_sig_out, placeholder_text="Select where to save .sig file...", width=380)
entry_sig_out.pack(side="left", padx=10)
def browse_sig_out():
    f_path = filedialog.asksaveasfilename(defaultextension=".sig", filetypes=[("Signature files", "*.sig"), ("All files", "*.*")])
    if f_path:
        entry_sig_out.delete(0, "end")
        entry_sig_out.insert(0, f_path)
btn_browse_so = ctk.CTkButton(frame_sig_out, text="Browse", width=90, command=browse_sig_out)
btn_browse_so.pack(side="left")

def on_sign():
    f_sign = entry_file_sign.get()
    p_key = entry_priv_key_file.get()
    s_out = entry_sig_out.get()
    res = sign_file(f_sign, s_out, p_key)
    if res is True:
        messagebox.showinfo("Success", "File signed successfully!")
    else:
        messagebox.showerror("Error", f"Failed to sign file:\n{res}")

btn_sign_action = ctk.CTkButton(tab_sign, text="Sign File", command=on_sign, fg_color="#1864ab", hover_color="#1864ab", height=38, font=ctk.CTkFont(size=14, weight="bold"))
btn_sign_action.pack(anchor="center", pady=20)


# --- Tab 3: Signature Verification ---
lbl_ver_desc = ctk.CTkLabel(tab_verify, text="Verify digital signature authenticity using a public RSA key.", font=ctk.CTkFont(size=13))
lbl_ver_desc.pack(anchor="w", padx=20, pady=(15, 10))

# File to Verify
frame_file_ver = ctk.CTkFrame(tab_verify, fg_color="transparent")
frame_file_ver.pack(fill="x", padx=20, pady=6)
lbl_fv = ctk.CTkLabel(frame_file_ver, text="Target File:", width=140, anchor="w")
lbl_fv.pack(side="left")
entry_file_ver = ctk.CTkEntry(frame_file_ver, placeholder_text="Select original file...", width=380)
entry_file_ver.pack(side="left", padx=10)
def browse_file_ver():
    f_path = filedialog.askopenfilename()
    if f_path:
        entry_file_ver.delete(0, "end")
        entry_file_ver.insert(0, f_path)
btn_browse_fv = ctk.CTkButton(frame_file_ver, text="Browse", width=90, command=browse_file_ver)
btn_browse_fv.pack(side="left")

# Signature File to Verify
frame_sig_ver = ctk.CTkFrame(tab_verify, fg_color="transparent")
frame_sig_ver.pack(fill="x", padx=20, pady=6)
lbl_sv = ctk.CTkLabel(frame_sig_ver, text="Signature File:", width=140, anchor="w")
lbl_sv.pack(side="left")
entry_sig_ver = ctk.CTkEntry(frame_sig_ver, placeholder_text="Select .sig file...", width=380)
entry_sig_ver.pack(side="left", padx=10)
def browse_sig_ver():
    f_path = filedialog.askopenfilename(filetypes=[("Signature files", "*.sig"), ("All files", "*.*")])
    if f_path:
        entry_sig_ver.delete(0, "end")
        entry_sig_ver.insert(0, f_path)
btn_browse_sv = ctk.CTkButton(frame_sig_ver, text="Browse", width=90, command=browse_sig_ver)
btn_browse_sv.pack(side="left")

# Public Key File
frame_pub_key_file = ctk.CTkFrame(tab_verify, fg_color="transparent")
frame_pub_key_file.pack(fill="x", padx=20, pady=6)
lbl_pubkf = ctk.CTkLabel(frame_pub_key_file, text="Public Key File:", width=140, anchor="w")
lbl_pubkf.pack(side="left")
entry_pub_key_file = ctk.CTkEntry(frame_pub_key_file, placeholder_text="Select public_key.pem...", width=380)
entry_pub_key_file.pack(side="left", padx=10)
def browse_pub_key_file():
    f_path = filedialog.askopenfilename(filetypes=[("PEM files", "*.pem"), ("All files", "*.*")])
    if f_path:
        entry_pub_key_file.delete(0, "end")
        entry_pub_key_file.insert(0, f_path)
btn_browse_pubkf = ctk.CTkButton(frame_pub_key_file, text="Browse", width=90, command=browse_pub_key_file)
btn_browse_pubkf.pack(side="left")

def on_verify():
    f_ver = entry_file_ver.get()
    s_ver = entry_sig_ver.get()
    p_key = entry_pub_key_file.get()
    res = verify_signature(p_key, s_ver, f_ver)
    if res is True:
        messagebox.showinfo("Verified", "Signature is VALID! The file has not been tampered with.")
    else:
        messagebox.showwarning("Invalid", "Signature verification FAILED! The signature or file is invalid.")

btn_ver_action = ctk.CTkButton(tab_verify, text="Verify Signature", command=on_verify, fg_color="#f08c00", hover_color="#f08c00", height=38, font=ctk.CTkFont(size=14, weight="bold"))
btn_ver_action.pack(anchor="center", pady=25)


# Run application
if __name__ == "__main__":
    app.mainloop()
