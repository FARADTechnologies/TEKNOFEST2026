<!-- Original TEKNOFEST / Pardus 2026 contest submission (Turkish, as sent).
     Personal data (name, e-mail) removed for privacy. The English write-up,
     PoC scripts and fixes are under ../findings/. -->

# Pardus Software Center - AutoAptUpdate Polkit Policy

**Gönderim tarihi:** 2026-06-23 · Pardus Hata Yakalama ve Öneri Yarışması 2026

```
Başlık
Pardus Software Center AutoAptUpdate Polkit Policy Yanlış Yapılandırması - Sudo Grubunda Olmayan Normal Kullanıcıların Şifre Sormadan Root Olarak apt update Çalıştırmasına İzin Verilmesi

Hata/Öneriyi kısaca tanımlayın.
Pardus Software Center'ın Polkit policy dosyasında (tr.org.pardus.pkexec.pardus-software.policy), tr.org.pardus.pkexec.pardus-software-autoaptupdateaction aksiyonu için allow_active ve allow_inactive değerleri "yes" olarak ayarlanmıştır. Bu yapılandırma, sudo grubunda olmayan normal kullanıcıların (örn: tester, uid=1006) şifre sormadan root yetkisiyle apt update komutunu çalıştırmasına olanak tanır. Bu bir kimlik doğrulama bypass zafiyetidir.

Hata türü
Güvenlik Açığı

Bulunan hatanın ilgili olduğu alanı belirtin.
Polkit Yetkilendirme Sistemi / Paket Yönetimi

Önem derecesi
Orta

Hatanın oluşması için izlenmesi gereken adımların tüm detayları ile belirtin.
1. Sistemde yeni bir normal kullanıcı hesabı oluşturun (sudo grubunda olmayacak şekilde):
   sudo useradd -m -s /bin/bash tester
   sudo passwd tester

2. Oluşturulan kullanıcının sudo grubunda olmadığını doğrulayın:
   id tester
   Çıktı: uid=1006(tester) gid=1007(tester) groups=1007(tester)
   Not: groups çıktısında "sudo" veya "admin" grubu bulunmamaktadır.

3. Oluşturulan kullanıcıya geçin:
   su - tester

4. Kullanıcı kimliğini doğrulayın:
   whoami → tester
   id → uid=1006(tester) gid=1007(tester) groups=1007(tester)

5. Polkit policy dosyasındaki ilgili bölümü kontrol edin:
   cat /usr/share/polkit-1/actions/tr.org.pardus.pkexec.pardus-software.policy | grep -A 10 "autoaptupdate"
   Çıktıda görüleceği üzere:
   <allow_any>auth_admin</allow_any>
   <allow_inactive>yes</allow_inactive>
   <allow_active>yes</allow_active>

6. Normal kullanıcı olarak pkexec komutunu çalıştırın:
   pkexec /usr/share/pardus/pardus-software/src/AutoAptUpdate.py

7. Komutun başarılı olduğunu doğrulayın:
   echo $?
   Çıktı: 0 (başarılı)

Tekrarlanamayan hataların/önerilerin bildirimlerinin değerlendirmeye alınmayacağını unutmayın.
Bu zafiyet her seferinde tekrarlanabilir. Sudo grubunda olmayan herhangi bir yerel kullanıcı (allow_active>yes sayesinde) veya oturum dışındaki servisler/cron job'lar (allow_inactive>yes sayesinde) bu aksiyonu şifresiz çalıştırabilir. Aynı kullanıcı (tester) ile defalarca tekrarlanabilir.

Gerçekleşen sonuç
Normal kullanıcı (tester, uid=1006, sudo grubunda değil) pkexec komutunu çalıştırdığında hiçbir kimlik doğrulama mekanizması (şifre sorma, authenticate dialog vb.) devreye girmeden apt update root yetkisiyle çalıştırılır. echo $? çıktısı 0 (başarılı) olarak döner. Aynı kullanıcı python3 /usr/share/pardus/pardus-software/src/AutoAptUpdate.py komutunu doğrudan çalıştırdığında Permission denied hatası alır; bu pkexec'in Polkit policy sayesinde yetki bypass ettiğini kanıtlar.

Bu durumun etkileri:
- Bilgi ifşasına (apt cache üzerinden kurulu paketlerin görülmesi)
- DoS saldırılarına (kötü amaçlı repo manipülasyonu)
- Diğer zafiyetlerle zincirleme saldırılara zemin hazırlar
- Sistemde yetki ayrımı (privilege separation) ilkesi ihlal edilir

Olması gereken sonuç (isteğe bağlı)
Polkit policy dosyasındaki ilgili aksiyon şu şekilde düzeltilmelidir:
   <action id="tr.org.pardus.pkexec.pardus-software-autoaptupdateaction">
     <defaults>
       <allow_any>auth_admin</allow_any>
       <allow_inactive>auth_admin</allow_inactive>
       <allow_active>auth_admin</allow_active>
     </defaults>
   </action>

Bu düzeltme, sadece yönetici yetkisine sahip kullanıcıların şifre girerek işlem yapmasını sağlar. Aynı dosyadaki diğer aksiyonlar (pardus-software-action, pardus-software-sysaction, pardus-software-groupaction) zaten auth_admin/auth_admin_keep kullanmaktadır; sadece autoaptupdateaction aksiyonu "yes" olarak ayarlanmıştır. Bu tutarsızlık bir yapılandırma hatasıdır.

Ekler (isteğe bağlı)
- Ekran görüntüsü 1: tester kullanıcısının oluşturulması ve sudo grubunda olmadığının doğrulanması (id tester çıktısı: groups=1007(tester))
- Ekran görüntüsü 2: tester kullanıcısıyla oturum açıldıktan sonra whoami ve id çıktıları
- Ekran görüntüsü 3: pkexec komutunun şifre sormadan çalıştırılması ve echo $? çıktısı (0)
- Ekran görüntüsü 4: Polkit policy dosyasındaki allow_active>yes ve allow_inactive>yes ayarlarının kanıtı
- Ekran görüntüsü 5 (isteğe bağlı): python3 ile doğrudan çalıştırıldığında Permission denied hatası (karşılaştırma kanıtı)
```
