import uuid
import codecs
import zipfile
from pathlib import Path

ALLOWED_CV_EXTENSIONS = (".pdf", ".doc", ".docx", ".txt")
ALLOWED_RECORDING_EXTENSIONS = (".mp4",)
MAX_CV_SIZE = 10 * 1024 * 1024  # 10 MB
MAX_RECORDING_SIZE = 500 * 1024 * 1024  # 500 MB
OLE_HEADER = b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"  # legacy .doc

CONTENT_TYPES = {
    ".pdf": "application/pdf",
    ".doc": "application/msword",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".txt": "text/plain",
    ".mp4": "video/mp4",
}

def cv_upload_path(instance, filename):
    extension = Path(filename).suffix.lower()
    return f"cvs/{uuid.uuid4().hex}/{uuid.uuid4().hex}{extension}"

def interview_recording_upload_path(instance, filename):
    extension = Path(filename).suffix.lower()
    return f"interviews/{uuid.uuid4().hex}/{uuid.uuid4().hex}{extension}"

def _is_docx(upload):
    try:
        with zipfile.ZipFile(upload) as zf:
            return "word/document.xml" in zf.namelist()
    except zipfile.BadZipFile:
        return False
    finally:
        upload.seek(0)

def _is_text(upload):
    sample = upload.read(8192)
    upload.seek(0)
    if b"\x00" in sample:
        return False
    try:
        # incremental decoder tolerates a multibyte character cut off at the sample edge
        codecs.getincrementaldecoder("utf-8")().decode(sample, final=False)
    except UnicodeDecodeError:
        return False
    return True


def _is_mp4(upload):
    header = upload.read(24)
    upload.seek(0)
    if len(header) < 16 or header[4:8] != b"ftyp":
        return False

    box_size = int.from_bytes(header[:4], "big")
    if box_size == 1:
        return len(header) >= 24 and 24 <= int.from_bytes(header[8:16], "big") <= upload.size
    return 16 <= box_size <= upload.size