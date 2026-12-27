#pragma once
#ifdef _WIN32
#ifdef SIMON_EXPORTS
#define API __declspec(dllexport)
#else
#define API __declspec(dllimport)
#endif
#else
#define API
#endif
extern "C" API float simon_sample(float input,float gain,float crush);
