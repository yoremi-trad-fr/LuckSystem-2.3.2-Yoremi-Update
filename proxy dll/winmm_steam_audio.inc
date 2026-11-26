/* Named WinMM imports used by the 32-bit Steam client. */
STEAM_AUDIO(mixerClose, (HMIXER mixer), (mixer))
STEAM_AUDIO(mixerGetControlDetailsA,
    (HMIXEROBJ mixer, LPMIXERCONTROLDETAILS details, DWORD flags), (mixer, details, flags))
STEAM_AUDIO(mixerGetDevCapsA,
    (UINT_PTR device, LPMIXERCAPSA caps, UINT size), (device, caps, size))
STEAM_AUDIO(mixerGetID, (HMIXEROBJ mixer, UINT *id, DWORD flags), (mixer, id, flags))
STEAM_AUDIO(mixerGetLineControlsA,
    (HMIXEROBJ mixer, LPMIXERLINECONTROLSA controls, DWORD flags), (mixer, controls, flags))
STEAM_AUDIO(mixerGetLineInfoA,
    (HMIXEROBJ mixer, LPMIXERLINEA info, DWORD flags), (mixer, info, flags))
STEAM_AUDIO(mixerOpen,
    (LPHMIXER mixer, UINT device, DWORD_PTR callback, DWORD_PTR instance, DWORD flags),
    (mixer, device, callback, instance, flags))
STEAM_AUDIO(mixerSetControlDetails,
    (HMIXEROBJ mixer, LPMIXERCONTROLDETAILS details, DWORD flags), (mixer, details, flags))
STEAM_AUDIO(waveInClose, (HWAVEIN wave), (wave))
STEAM_AUDIO(waveInMessage,
    (HWAVEIN wave, UINT message, DWORD_PTR first, DWORD_PTR second), (wave, message, first, second))
STEAM_AUDIO(waveInOpen,
    (LPHWAVEIN wave, UINT device, LPCWAVEFORMATEX format, DWORD_PTR callback, DWORD_PTR instance, DWORD flags),
    (wave, device, format, callback, instance, flags))
STEAM_AUDIO(waveOutClose, (HWAVEOUT wave), (wave))
STEAM_AUDIO(waveOutMessage,
    (HWAVEOUT wave, UINT message, DWORD_PTR first, DWORD_PTR second), (wave, message, first, second))
STEAM_AUDIO(waveOutOpen,
    (LPHWAVEOUT wave, UINT device, LPCWAVEFORMATEX format, DWORD_PTR callback, DWORD_PTR instance, DWORD flags),
    (wave, device, format, callback, instance, flags))
