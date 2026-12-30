# An-toàn-thông-tin-giữa-kì-20231.pdf

- doc_id: `is-exam-gk20231`
- nguồn: `information-security/past-exams/An-toàn-thông-tin-giữa-kì-20231.pdf`
- loại: exam
- số trang: 6
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Information Security – Midterm
Time allowed: 45min
Hanoi University of Science and
Technology
Per each student, let X be the number determined by the last two digits of your Student Number (e.g. SN= 1234567890 ➔ X=90).
Also, let Y = X mod 4.


## Trang 2
<a id="p2"></a>

1. Cryptanalysis
A language has an alphabet of only 4 letters with frequencies as follow: Pa
=40%, Pb
=20%, Pc
=10% and Pd
=30%. Create an encryption
function from this alphabet {a,b,c,d} into the set of numbers 0-9 to make this encryption scheme become the hardest to cryptanalyze.
Explain your idea.
2. RSA cryptosystem
Let k be Y*2+1
You are asked to construct an RSA public key through the following steps
1) Construct public key for e being the minimum appropriate natural number and n=p*q where p and q are selected from the range (10+k, 20+k)
2) Find the corresponding private key d (use the extended GCD algorithm for higher grade)
3) Find the ciphertext of M = 00010001 ⊕ (Y mod 16)
4) How can you send message M securely as well as authentically.


## Trang 3
<a id="p3"></a>

3. MAC code
Assume that H is a cryptographic hash function with output size (Y+2)*16 bits.
Assume that Scorpion-i (i=1-9) is a specifically designed line of hardware chips for computing H, where Scorpion-i can create 10^i * 1000 hash values a second
(e.g. Scorpion-2 can do 100,000 hashes/sec). This product line is the best, fastest and affordable, in the market, priced at i^(i/2) *$1000 (e.g $2000 for i=2, $16000 for i=4).
The computer host of a bank center is connected to 100 branches which have to constantly report to the host by sending numerous datafiles of 3 specialized formats A, B and C with fixed sizes of 1200, 1500 and 1800 bytes, respectively.
The data is sent in packets of size 128 bytes, including a MAC code computed using the Scorpion chips mentioned. The bank host is expected to receive up to
(Y+1)*100Gbytes data per hour with at least 50% in C-datafiles. At least how much the bank needs to invest on the Scorpion chips ?


## Trang 4
<a id="p4"></a>

Information Security – Midterm
Time allowed: 45min
Hanoi University of Science and
Technology
Per each student, let X be the number determined by the last two digits of your Student Number (e.g. SN= 1234567890 ➔ X=90).
Also, let Y = X mod 4.


## Trang 5
<a id="p5"></a>

1. Cryptanalysis
An affine cipher combines additive and multiplicative ciphers such that Y= X*Z1
+Z2
mod n where Y, X and (Z1
,Z2
) are the
ciphertext, plaintext and the key. If the plaintexts are in a language of an alphabet of size n=30 then how many different possible key are there for this affine cipher?
2. RSA cryptosystem
You are asked to construct an RSA cryptosystem through the following steps
Set e=Y*2+3 then follow these steps below
1) Select p and q from the range (10, 20) and construct public key
(e, n=p*q) accordingly.
2) Find the corresponding private key d (use the extended GCD algorithm for higher grade)
3) Find the ciphertext of M = 00010010 ⊕ (N mod 16)
4) How can you send message M securely as well as authentically.


## Trang 6
<a id="p6"></a>

3. Birthday Attack
Assume that H is a cryptographic hash function with output size (Y+9)*8 bits.
Assume that Scorpion-i (i=1-9) is a specifically designed line of hardware chips for computing H, where Scorpion-i can create 10^i * 1000 hash values a second
(e.g. Scorpion-2 can do 100,000 hashes/sec). This product line is the best, fastest and affordable, in the market, priced at i^(i/2) *$1000 (e.g $2000 for i=2, $16000 for i=4).
Mallory wants to cheat Alice for digitally signing an important document that bears some conditions unfavorable to Alice. Having just learned that Alice uses H for producing her digital signature Mallory has only 24 hours to prepare for the cheating. Mallory already created MultiplyText, a software that can create a million of digitally different documents per second from the same document A given as input, all of which still contains exactly the same content as in A. Given such condition, how much money Mallory need to spend in order to cheat Alice with probability of success 75% (by faking another document that contains Alice favorable conditions and making her to sign on it instead)? Explain carefully by analyzing the probability of Mallory success.
