import os
import socket
import string
import sys

def writefile(path,data):
    try:
        with open(path,"w") as f:
            f.write(str(data))
            f.flush()
    except:
        return False
    return True

def readfile(path):
    if not os.path.exists(path):
        return ""
    try:
        with open(path,"r") as f:
            return f.read().strip()
    except Exception as e:
        print(e)
        return ""

def listdir(path):
    if os.path.isdir(path):
        return os.listdir(path)
    return []


def strings(filename, min=4):
    with open(filename, errors="ignore") as f:
        result = ""
        for c in f.read():
            if c in string.printable:
                result += c
                continue
            if len(result) >= min:
                yield result
            result = ""
        if len(result) >= min:
            yield result


_lock_socket = None


def singleinstance():
    global _lock_socket
    try:
        s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        s.bind('\0ppm_notify_lock')
        _lock_socket = s
    except socket.error:
        sys.exit(0)
