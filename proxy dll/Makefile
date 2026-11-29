ARCH    ?= x64
PROXY   ?= version

ifeq ($(ARCH),x86)
CC      := i686-w64-mingw32-gcc
else
CC      := x86_64-w64-mingw32-gcc
endif

CFLAGS  := -O2 -Wall -Wextra -Wno-unused-parameter
LDFLAGS := -shared -s -static-libgcc -Wl,--subsystem,windows
ifeq ($(ARCH),x86)
LDFLAGS += -Wl,--enable-stdcall-fixup
endif

SRC_DIR := $(if $(wildcard src/version.c),src,.)
SOURCE  := $(SRC_DIR)/version.c

ifeq ($(PROXY),winmm)
CFLAGS  += -DLUCKPROXY_WINMM
PROXY_DEPS := $(SRC_DIR)/winmm_steam_audio.inc
endif

PATCH_DIR ?= .
TARGET    := $(PATCH_DIR)/$(PROXY).dll
PATCH_H   := $(PATCH_DIR)/patches.h
DEF_FILE  := $(SRC_DIR)/$(PROXY).def

all: $(TARGET)

$(TARGET): $(SOURCE) $(DEF_FILE) $(PATCH_H) $(PROXY_DEPS)
	$(CC) $(CFLAGS) -I$(PATCH_DIR) $(LDFLAGS) -o $@ $(SOURCE) $(DEF_FILE)

clean:
	rm -f $(TARGET)

.PHONY: all clean
