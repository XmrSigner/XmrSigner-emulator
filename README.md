# XmrSigner Emulator (fork of [SeedSigner Emulator](https://github.com/enteropositivo/seedsigner-emulator)
> Allows to execute [XmrSigner](https://github.com/XmrSigner/xmrsigner) air-gapped hardware wallet in your desktop (windows/linux/mac)

![Emulator window](img/screen.png)


## Todo
See the separate [Todo list](Todo.md)

## How it works
A new display driver that replaces the existing _SeedSigner ST7789 1.3_ driver, making possible to execute the device in a desktop enviroment.

> Use it with the integrated buttons or with your keyboard ( Arrow Keys, Enter, 1,2,3 )

The Emulator will probably not work with [SeedSigner](https://github.com/SeedSigner/seedsigner) anymore and is only tested with [XmrSigner](https://github.com/XmrSigner/xmrsigner).

To run the **XmrSigner Emulator** on Linux you need to clone [XmrSigner](https://github.com/XmrSigner/xmrsigner) and [XmrSigner Emulator](https://github.com/XmrSigner/XmrSigner-emulator) in the same folder, then create a virtual environment with `python3 -m venv .emulator && source .emulator/bin/activate`, `make install`, `make load` and `make run` and you are running on Linux the the emulator. On Windows or MacOS I'm not yet aware if there is a an overlay file system (`mount -t overlay`) which is used to run the emulator without to touch anything on any repository.

If you have more then one camera on the system there will appear a dropdown list on the upper left corner to select the camera which will be used next time.

Only tested on linux.

## Quickstart (Linux, win32, MacOS coming soon)

### First you need to have OTS library installed on your system, for now:

#### For Linux
```
git clone -b remerge_otslib --recursive https://github.com/MoneroSDK/monero-ots.git
cd monero-ots
mkdir -p build
cd build
cmake ../ots/CMakeList.txt
make
sudo make install
```

### Linux
Do following in your console:
```
mkdir -p xmrsigner
cd xmrsigner
git clone https://github.com/XmrSigner/xmrsigner.git
git clone https://github.com/XmrSigner/XmrSigner-emulator
cd xmrsigner-emulator
python3 -m venv .emulator
source .emulator/bin/activate
make install
make load
make run
make unload
deactivate
```

For all future uses you can use it simply with:
```
cd xmrsigner-emulator
source bin/activate
make load && make run; make unload
```

### Windows
Run the following script to install dependencies:
```
powershell -Command "& {Invoke-Expression ((New-Object System.Net.WebClient).DownloadString('https://raw.githubusercontent.com/DiosDelRayo/xmrsigner-emulator/master/dependencies.ps1?v=' + (Get-Date -Format 'yyyyMMddHHmmss')))}"
```

You need to install also [vcredist](https://www.microsoft.com/en-US/download/details.aspx?id=40784) for your machine.

Then you can build the executable with (not tested with current versions):
```
.\quickstart.bat executable
```

or run simply the emulator with:
```
.\quickstart.bat load
```
to copy all in on file and then finally:
```
.\quickstart.bat run
```

### MacOS
I thought already Windows is the hell (and it was), but MacOS...
Well, seems that Python TCL/TK is utterly broken. Had years ago that issue, and switched to PyQt because of that. I can't get it work in the VM. With docker it should work, but I can't test. How I have no more Apple machines - end I don't plan ever in my life to get any Apple device. You are on your own except sombody else will test it and gives feedback.

So you can try:
```
docker pull vthor/xmrsigner-emulator
VIDEO_DEVICE=/dev/video0
docker run -e DISPLAY=:0 --device=${VIDEO_DEVICE} vthor/xmrsigner-emulator
```

## Executables
Linux executables can be found in the github releases.

## Thank you

Thank you for your work [@EnteroPositivo](https://twitter.com/enteropositivo)on X.
