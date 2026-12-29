# HORIZON RUSH — UE5 C++ Starter

यह Unreal Engine 5 के लिए शुरुआती C++ arcade-car pawn source है। यह अभी पूरा गेम या Android APK नहीं है।

## इस्तेमाल करने का तरीका

1. Unreal Engine 5 में **Games → Blank → C++** प्रोजेक्ट बनाएं।
2. Project का नाम `HorizonRush` रखें।
3. Unreal Editor बंद करें।
4. `Source/HorizonRush/` की फाइलें अपने प्रोजेक्ट के इसी फ़ोल्डर में कॉपी करें।
5. `.uproject` पर right-click करके project files generate करें (Windows पर) और IDE में build करें।
6. Editor खोलें, एक Blueprint class `BP_HRArcadeCar` बनाएं जो `HRArcadeCarPawn` से derived हो।
7. Blueprint में `CarBody` पर किसी वैध car mesh को assign करें। Mesh की collision और physics simulation सक्षम होनी चाहिए।
8. Project Settings → Input में ये mappings बनाएं:
   - Axis `HR_Throttle`: W = +1, S = -1
   - Axis `HR_Steer`: A = -1, D = +1
   - Axis `HR_Brake`: Space = +1 (Axis mapping)
   - Action `HR_Nitro`: Left Shift
9. GameMode में `BP_HRArcadeCar` को Default Pawn Class बनाएं।

## Android / Touch

यह starter अभी keyboard input mappings के साथ है। Android के लिए UMG touch buttons या Enhanced Input touch controls जोड़ने होंगे। Android SDK/NDK, UE Android platform setup और compatible build machine की भी जरूरत होगी।

## महत्वपूर्ण सीमाएं

- यह arcade physics prototype है, Chaos Vehicles आधारित पूर्ण vehicle simulation नहीं।
- इसमें Lamborghini का licensed model शामिल नहीं है। अपना वैध/अधिकृत vehicle mesh जोड़ें।
- Open-world map, missions, traffic AI, audio, menus और mobile optimization आगे के काम हैं।
- वास्तविक UE5 Android APK इस source bundle से अपने-आप तैयार नहीं होता।
