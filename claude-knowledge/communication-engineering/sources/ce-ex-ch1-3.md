# Exercise_Chap1-Chap3 (1).pdf

- doc_id: `ce-ex-ch1-3`
- nguồn: `communication-engineering/exercises/Exercise_Chap1-Chap3 (1).pdf`
- loại: exercise
- số trang: 4
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
1.11 EXERCISE CHAPTER 1
Bài tập 1.9. Given a system with bandwidth B = 10 [MHz] and signal-to-noise ratio SNR = 15 [dB]. Calculate the channel capacity.
Bài tập 1.10. A transmission channel uses bandwidth B = 5 [MHz] with transmitted signal power P = 10 [mW], and white noise with power spectral density N0 =
10^(−9) [W/Hz]. Calculate the channel capacity using Shannon’s formula.
Bài tập 1.11. Compare the theoretical maximum data transmission rates of two communication systems A and B. Determine which system has the larger capacity.
- System A: bandwidth 20 [MHz], SNR = 10 [dB]
- System B: bandwidth 10 [MHz], SNR = 20 [dB]
Bài tập 1.12. A student is researching a 5G network with an expected data rate of
1 [Gbps]. Assuming SNR = 30 [dB], calculate the minimum bandwidth required to achieve this rate.
Bài tập 1.13. Given the block diagram of a basic communication system consisting of: source, source encoder, channel encoder, modulator, transmission channel, demodulator, channel decoder, source decoder. Perform the following tasks
1. Describe the function of each block.
2. Give a real-world example corresponding to each block (e.g., MP3 for source encoding, Hamming code for channel encoding...).
Bài tập 1.14. A telecommunications company is deploying a data transmission network in a mountainous region where the transmission channel has a low SNR
(˜
5 dB). Answer the following:
1. Why is the channel capacity limited in this area?
2. What solutions (technical or architectural) could improve performance?
Bài tập 1.15. Given a communication system whose Shannon channel capacity is computed as
R = B log2
1 +
S
BN0
. (1.7)
Given that the bandwidth B ∈ [Bmin, Bmax], determine the value of B that maximizes the channel capacity.
Bài tập 1.16. Given a communication system whose Shannon channel capacity is computed as 1.7. Assuming the signal energy is finite, find the limit of the channel capacity as a function of bandwidth. Hint: Use the approximation log2
(1 + x) ≈
x log2
e when x is sufficiently large.
20


## Trang 2
<a id="p2"></a>

CHƯƠNG 2. TÍN HIỆU
2.11 EXERCISE CHAPTER 2
Bài tập 2.10. Distinguish between the concepts of continuous-time signal and discrete-time signal versus analog signal and digital signal.
Bài tập 2.11. For the following signals, classify them according to the criteria learned (continuous/discrete, analog/digital, periodic/non-periodic, energy/power, deterministic/random):
1. Temperature data measured every minute throughout the day.
2. Sine wave x(t) = sin(2πt).
3. Heart rate sequence measured from a biological sensor.
4. Binary data controlling a device: x[n] = {0, 1, 0, 1, . . . }.
Bài tập 2.12. Given the signal x(t) = rect(t), a rectangular function equal to 1 on the interval [−1, 1] and equal to 0 outside this interval. Sketch and describe the following signals:
1. x(t − 1)
2. x(2t)
3. x(−t + 1)
Bài tập 2.13. A signal x(t) has a highest frequency component of fmax = 6 kHz.
1. What is the minimum sampling frequency required according to the Nyquist theorem?
2. If sampled at fs = 8 kHz, what happens? What about fs = 4 kHz?
Bài tập 2.14. Explain the difference between a power signal and an energy signal.
Give a specific illustrative example for each type.
Bài tập 2.15. The signal x(t) = cos(2πt) is a deterministic signal. If we add white noise n(t) to form y(t) = cos(2πt)+n(t), is y(t) still a deterministic signal? Explain.
Bài tập 2.16. The signal x(t) = Ae^(−at) with A > 0, a > 0. Determine whether this signal is an energy signal or a power signal. Calculate the energy or power
(whichever applies).
Bài tập 2.17. Developing an application for recording and playing back speech.
Briefly describe the process of signal conversion from analog → digital → storage
→ playback (digital → analog). Relate this to the concepts learned in this chapter.
Bài tập 2.18. Let x(t) be a continuous-time signal. Prove the following statements
a) If the energy of x(t) is finite, then the average power of x(t) is zero.
b) If the average power of x(t) is nonzero, then x(t) has infinite energy.
40


## Trang 3
<a id="p3"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
3.11 EXERCISE CHAPTER 3
Bài tập 3.8. Given the data uT = (10011100 . . .) with bit rate Rb = 1 [Mbps] and signal constellation
M = {s1(t) = −3PT (t), s2(t) = −PT (t), s3(t) = PT (t), s4(t) = 3PT (t)} . (3.25)
Solve the following problems
a) Define the Hamming space and perform the data labeling process.
b) Construct and sketch the transmitted waveform s(t).
Bài tập 3.9. Given the binary bit sequence uT = (10011100 . . .) with bit rate Rb =
1 [Mbps] and signal constellation
M = {s1(t) = V PT (t) cos (2πf0t) , s2(t) = V PT (t) sin (2πf0t) , s3(t) = −V PT (t) cos (2πf0t) , s4(t) = −V PT (t) sin (2πf0t)} ,
(3.26)
with f0 = 1 [MHz]. Solve the following problems
a) Define the Hamming space and perform the data labeling process.
b) Construct and sketch the transmitted waveform s(t).
Bài tập 3.10. Given the binary data sequence uT = (10011100 . . .) with bit rate
Rb = 1 [Mbps]. Solve the following problems
a) Construct and sketch the transmitted waveform s(t) using bipolar NRZ.
b) Construct and sketch the transmitted waveform s(t) using unipolar NRZ.
c) Construct and sketch the transmitted waveform s(t) using bipolar RZ.
d) Construct and sketch the transmitted waveform s(t) using unipolar RZ.
Bài tập 3.11. Given the Hamming space H3
. Perform the following:
a) List all the vectors in the space H3
.
b) Calculate the Hamming distance between the pairs of vectors (000) and (111);
(101) and (100); (001) and (011).
c) Find the number of pairs of vectors in H3 with Hamming distance equal to 1.
Bài tập 3.12. A communication system uses a modulation scheme with a signal constellation consisting of m = 8 signals. Perform the following:
a) Determine the number of bits k required to map onto this signal constellation.
b) List the corresponding Hamming space Hk
.
63


## Trang 4
<a id="p4"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
c) Propose a reasonable binary labeling scheme for the 8 signals in the constellation.
Bài tập 3.13. A data transmission system uses sampling and quantization to convert an analog signal into a digital signal. Perform the following:
a) Describe the role of sampling and quantization in a digital communication system.
b) Suppose the signal is sampled at frequency fs = 8 [kHz] and each sample is quantized using 3 bits. Calculate the data rate (bit rate) of the resulting binary sequence.
Bài tập 3.14. A binary signal sequence uT = (10101010) is transmitted through a noisy channel. At the receiver, the sequence ˆ uT = (10100010) is received. Perform the following:
a) Calculate the Hamming distance between the two sequences.
b) State the number of transmission errors that occurred and evaluate the degree of deviation.
64
