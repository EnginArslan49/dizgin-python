"""Dizgin: toplu dosya adlandırma (masaüstü). Geliştirici: Engin ARSLAN. MIT Lisansı."""
import datetime, hashlib, json, os, queue, re, shutil, sys, threading, unicodedata, uuid, webbrowser
import tkinter as tk
from tkinter import ttk, filedialog

OUTPUT = "Dizgin - Engin ARSLAN"
CONFIG = os.path.join(os.environ.get("APPDATA") or os.path.expanduser("~"), "Dizgin.json")
LINKS = {"GitHub": "https://github.com/EnginArslan49/dizgin-python", "E-posta": "mailto:arslanengin3175@mail.com",
         "Instagram": "https://www.instagram.com/49engn04", "YouTube": "https://www.youtube.com/@ramkafe",
         "LinkedIn": "https://www.linkedin.com/in/engin-arslan-49e04/"}
# Dil metinleri (tek dosyalık exe için koda gömüldü)
TEXTS = json.loads(r"""{"tr":{"home":"Ana sayfa","guide":"Kullanım rehberi","dev":"Geliştirici Mesajı","intro":"Dosyaların cihazından çıkmaz. Değişikliği önce görür, sonra onaylarsın.","pickDir":"Klasör aç","pickFiles":"Dosya seç","clear":"Başka dosya seç","old":"Eski ad","ext":"Uzantı","size":"Boyut","date":"Tarih ekle","new":"Yeni ad","status":"Durum","more":"Daha fazla göster","apply":"Adları değiştir (taşı)","zip":"ZIP olarak indir","undo":"Geri al","stop":"Durdur","ok":"Tamam","cancel":"Vazgeç","theme":"Temayı değiştir","empty":"Başlamak için dosya veya klasör seç.","total":"Toplam","change":"Değişecek","bad":"Hatalı","conflicts":"Çakışma","s_ok":"Uygun","s_same":"İsim değişmedi","s_invalid":"Geçersiz ad","s_conflict":"İsim çakışması","modeReal":"Orijinal dosyaların adları değişecek. Alt klasörlere dokunulmaz.","modeZip":"Orijinaller değişmez; yeni adlı kopyalar kaydedilir.","modeUnsupported":"Bu tarayıcıda adlar doğrudan değiştirilemez. Yeni adlı kopyaları indirebilirsin.","warn":"İşlem bitene kadar sayfayı kapatmayın ve bu dosyaları açmayın.","steps":"adım","success":"Başarılı","failure":"Başarısız","rolled":"Yapılan değişiklikler geri alındı.","stuck":"Bazı dosyalar geri alınamadı. Aşağıdaki güncel adları kontrol et.","e_stopped":"İşlem durduruldu.","e_permission":"İzin yok veya geri çekildi.","e_changed":"Bir dosya değişmiş.","e_exists":"Hedef ad zaten var.","e_unknown":"İşlem yapılamadı.","tooBig":"ZIP modu sınırı 500 MB.","zipDone":"ZIP hazırlandı. Orijinaller değiştirilmedi.","cdn":"Bir kütüphane yüklenemedi. İnternet bağlantını kontrol edip sayfayı yenile.","prefix":"Önek","suffix":"Sonek","find":"Bul","replace":"Değiştir","matchCase":"Büyük/küçük harfe duyarlı","remove":"Kaldırılacak karakterler","trim":"Baş/son boşlukları temizle","collapse":"Çoklu boşluğu teke indir","spaces":"Boşluklar","spaces_":"Koru","spaces__":"Alt çizgi","spaces_-":"Tire","case":"Harf biçimi","case_":"Koru","case_upper":"TÜMÜ BÜYÜK","case_lower":"tümü küçük","case_title":"Her Kelime Büyük","case_first":"İlk harf büyük","date_":"Ekleme","date_modified":"Dosyanın son değiştirilme tarihi","date_custom":"Seçtiğim tarih","customDate":"Seçilen tarih","format":"Tarih biçimi","format_iso":"YYYY-MM-DD","format_dmy":"DD-MM-YYYY","format_compact":"YYYYMMDD","number":"Numaralandırma","number_":"Seçilmedi","number_after":"Sonda","number_before":"Başta","start":"Başlangıç","step":"Artış","digits":"Basamak","sep":"Ayırıcı","changeExt":"Uzantıyı değiştir (dosya biçimi dönüşmez)","newExt":"Yeni uzantı","guideText":"1. Klasör veya dosya seçin.\n2. İşlemi seçip kuralı yazın.\n3. Kopyala veya Taşı seçin, klasör gösterin.\n4. Listeyi kontrol edip onaylayın.\n\nAynı klasörü hedef seçerek taşırsanız adlar yerinde değişir ve “Geri al” kullanılabilir.","devText":"Dizgin, bilgisayarınızdaki dosya ve klasörleri yeniden adlandırma işlemlerini daha pratik, düzenli ve kontrollü bir şekilde gerçekleştirebilmeniz için geliştirilmiş web tabanlı bir araçtır.\n\nKullanım kolaylığı ve işlevsellik ön planda tutularak tasarlanan Dizgin, günlük dosya yönetimi işlemlerini kolaylaştırmayı ve bu süreçte zaman kazanmanızı sağlamayı amaçlar.\n\nGizlilik ve veri güvenliği, projenin temel geliştirme öncelikleri arasındadır. Dosya ve klasör işlemlerinin mümkün olduğunca tarayıcınız ve kendi cihazınız üzerinden gerçekleştirilmesi hedeflenmiştir.\n\nDizgin'i ücretsiz olarak kullanabilir, görüşlerinizi, önerilerinizi ve karşılaştığınız sorunları paylaşarak projenin gelişimine katkıda bulunabilirsiniz.\n\nDizgin'i tercih ettiğiniz için teşekkür eder, iyi çalışmalar dilerim.","h1":"Toplu dosya ve klasör içeriği adlandırma","step1":"Dosyalarını seç","step2":"Ne yapmak istiyorsun?","step3":"Kontrol et ve bitir","dDir":"Klasördeki tüm dosyalar","dFiles":"Bir veya birçok dosya","t_add":"Başına veya sonuna ekle","t_replace":"Kelime değiştir","t_number":"Numara ver","t_date":"Tarih ekle","t_case":"Büyük/küçük harf","t_clean":"Temizle","t_adv":"Uzantı","reset":"Seçimleri sıfırla","example":"Örnek","t_name":"Yeni ad ver","newName":"Yeni ad (eski adın yerine geçer)","newNameHint":"Örnek: Resim","ascii":"Türkçe karakterleri kaldır (ç→c, ş→s)","wait":"İşlem sürüyor. Bitmesini bekleyin veya durdurun. Sayfayı kapatmayın.","undoing":"Durduruluyor, yapılan değişiklikler geri alınıyor…","kvkk":"KVKK ve Gizlilik","faq":"Sık sorulan sorular","q1":"Dizgin nedir?","a1":"Dizgin, dosya adlarını toplu değiştiren ücretsiz bir masaüstü uygulamasıdır.","q2":"Dosyalarım internete yükleniyor mu?","a2":"Hayır. Dosyalarınız cihazınızda işlenir, hiçbir sunucuya gönderilmez.","q3":"Eski adları silip yeni ad verebilir miyim?","a3":"Evet. “Yeni ad ver” bölümüne adı yazın; dosyalar 001, 002 diye numaralanır.","q4":"Hangi bilgisayarda çalışır?","a4":"Windows bilgisayarlarda.","kvkkText":"Dosyalarınız yalnızca bilgisayarınızda işlenir; hiçbir yere gönderilmez. Dil, tema ve mesaj tercihi bilgisayarınızda Dizgin.json dosyasında saklanır. Sosyal bağlantılar tarayıcınızda açılır.\n\nKVKK soruları için: arslanengin3175@mail.com","faqNav":"SSS","menu":"Menü","devClose":"Kapat","alert":"dosyada sorun var. Düzeltmeden devam edemezsiniz.","why_invalid":"Ad boş, çok uzun veya kullanılamayan karakter içeriyor","why_conflict":"Bu ad başka bir dosyayla aynı oluyor","badChars":"Bu karakterler dosya adında kullanılamaz: \\ / : * ? \" < > |","d1":"1Engin-ARSLAN0.pdf","d2":"2Engin-ARSLAN1.pdf","d3":"3Engin-ARSLAN2.pdf","saveCopy":"Kopyaları kaydet","saveIn":"Nereye kaydedilsin?","optCopy":"Yeni klasöre kopyala (önerilen)","optOrig":"Orijinal dosyaları değiştir (taşı)","disclaimer":"Orijinal dosyalarınızın adları doğrudan değiştirilecek. Elektrik kesintisi, tarayıcının kapanması veya izin kaybı gibi durumlarda adlar yarım kalabilir ya da veri kaybı yaşanabilir. Yedek almak ve sonuçları kontrol etmek sizin sorumluluğunuzdadır. Geliştirici doğabilecek zararlardan sorumlu tutulamaz.","accept":"Okudum, kabul ediyorum","sign":"Saygılarımla,\nEngin ARSLAN","scrollTop":"Yukarı çık","dropHint":"İpucu: Klasörü buraya sürükleyip bırakırsanız tarayıcının görüntüleme izni sorusu çıkmadan açılabilir.","thanksTitle":"İşlem tamamlandı","thanks":"Dizgin’i kullandığınız için teşekkür ederiz. İyi çalışmalar dileriz.","mail":"E-posta gönder","looseNote":"Dosyalar seçtiğiniz klasöre yeni adlarıyla taşınacak: kopyalar doğrulandıktan sonra asıllar kalıcı olarak kaldırılır. Tarayıcı izin isteyebilir. Yedek almak sizin sorumluluğunuzdadır.","dropNow":"Dosyaları bırakın","delTitle":"Taşımayı tamamlayın","delAsk":"dosyanın taşınması için tarayıcı izni gerekiyor. Devam edip izin verin.","noMove":"Bu dosyalar taşınamıyor. Dosyaları “Dosya seç” düğmesiyle yeniden seçin veya klasörü açın.","remain":"Silinemeyen asıllar (yerinde duruyor)","moved":"Taşınan","selected":"Seçili","destPick":"Klasör seç","destNone":"Henüz klasör seçilmedi","noRule":"dosya seçili. Henüz bir değişiklik yok: 2. adımda ne yapmak istediğinizi yazın."},"en":{"home":"Home","guide":"User guide","dev":"Developer message","intro":"Your files stay on your device. You see every change before you confirm.","pickDir":"Open a folder","pickFiles":"Choose files","clear":"Choose other files","old":"Old name","ext":"Extension","size":"Size","date":"Add date","new":"New name","status":"Status","more":"Show more","apply":"Rename files (move)","zip":"Download as ZIP","undo":"Undo","stop":"Stop","ok":"OK","cancel":"Cancel","theme":"Toggle theme","empty":"Choose files or a folder to begin.","total":"Total","change":"To change","bad":"Invalid","conflicts":"Conflicts","s_ok":"Ready","s_same":"Unchanged","s_invalid":"Invalid name","s_conflict":"Name conflict","modeReal":"Original files will be renamed. Subfolders are not touched.","modeZip":"Originals stay unchanged; renamed copies are saved.","modeUnsupported":"This browser cannot rename in place. You can download renamed copies.","warn":"Do not close the page or open these files until it finishes.","steps":"steps","success":"Succeeded","failure":"Failed","rolled":"Changes made were rolled back.","stuck":"Some files could not be restored. Check the current names below.","e_stopped":"Stopped.","e_permission":"Permission missing or revoked.","e_changed":"A file has changed.","e_exists":"Target name already exists.","e_unknown":"The operation failed.","tooBig":"ZIP mode is limited to 500 MB.","zipDone":"ZIP created. Originals were not changed.","cdn":"A library failed to load. Check your connection and reload.","prefix":"Prefix","suffix":"Suffix","find":"Find","replace":"Replace with","matchCase":"Match case","remove":"Characters to remove","trim":"Trim ends","collapse":"Collapse spaces","spaces":"Spaces","spaces_":"Keep","spaces__":"Underscore","spaces_-":"Hyphen","case":"Letter case","case_":"Keep","case_upper":"UPPERCASE","case_lower":"lowercase","case_title":"Title Case","case_first":"Sentence case","date_":"None","date_modified":"File's last modified date","date_custom":"A date I choose","customDate":"Chosen date","format":"Date format","format_iso":"YYYY-MM-DD","format_dmy":"DD-MM-YYYY","format_compact":"YYYYMMDD","number":"Numbering","number_":"Not chosen","number_after":"After","number_before":"Before","start":"Start","step":"Step","digits":"Digits","sep":"Separator","changeExt":"Change extension (does not convert the format)","newExt":"New extension","guideText":"1. Choose a folder or files.\n2. Pick an action and fill in the rule.\n3. Choose Copy or Move and select a folder.\n4. Check the list and confirm.\n\nMoving into the same folder renames in place and allows Undo.","devText":"Dizgin is a web tool that makes renaming files and folders on your computer more practical, organized and controlled.\n\nDesigned around ease of use, it aims to simplify daily file management and save you time.\n\nPrivacy and data security are core priorities. File operations are meant to happen in your browser, on your own device, as far as possible.\n\nDizgin is free. Share your feedback, suggestions and problems to help it improve.\n\nThank you for choosing Dizgin.","h1":"Bulk rename files and folder contents","step1":"Choose your files","step2":"What do you want to do?","step3":"Check and finish","dDir":"All files in a folder","dFiles":"One or many files","t_add":"Add to start or end","t_replace":"Replace words","t_number":"Number them","t_date":"Add a date","t_case":"Letter case","t_clean":"Clean up","t_adv":"Extension","reset":"Reset choices","example":"Example","t_name":"New name","newName":"New name (replaces the old one)","newNameHint":"Example: Holiday","ascii":"Remove Turkish characters (ç→c, ş→s)","wait":"Working. Wait for it to finish or stop it. Do not close the page.","undoing":"Stopping and undoing the changes…","kvkk":"Privacy and KVKK","faq":"Frequently asked questions","q1":"What is Dizgin?","a1":"Dizgin is a free desktop app that renames files in bulk.","q2":"Are my files uploaded?","a2":"No. Your files are processed on your device and sent to no server.","q3":"Can I replace the old names completely?","a3":"Yes. Type a name under “New name”; files are numbered 001, 002.","q4":"Which computers run it?","a4":"Windows computers.","kvkkText":"Your files are processed only on your computer. Language, theme and message preference are kept in Dizgin.json. Social links open in your browser.\n\nPrivacy questions: arslanengin3175@mail.com","faqNav":"FAQ","menu":"Menu","devClose":"Close","alert":"file(s) have a problem. Fix them to continue.","why_invalid":"Name is empty, too long or has characters that are not allowed","why_conflict":"This name would be the same as another file","badChars":"These characters cannot be used in file names: \\ / : * ? \" < > |","d1":"1Engin-ARSLAN0.pdf","d2":"2Engin-ARSLAN1.pdf","d3":"3Engin-ARSLAN2.pdf","saveCopy":"Save copies","saveIn":"Where should it be saved?","optCopy":"Copy to a new folder (recommended)","optOrig":"Change the original files (move)","disclaimer":"Your original files will be renamed directly. A power cut, a closed browser or lost permission can leave names half changed or cause data loss. Backing up and checking the results is your responsibility. The developer is not liable for any damage.","accept":"I have read and accept","sign":"Kind regards,\nEngin ARSLAN","scrollTop":"Back to top","dropHint":"Tip: drag a folder here to open it, usually without the browser’s view permission question.","thanksTitle":"All done","thanks":"Thank you for using Dizgin. We wish you a productive day.","mail":"Send an email","looseNote":"Files will be moved to the folder you choose with their new names: once the copies are checked, the originals are permanently removed. The browser may ask for permission. Backing up is your responsibility.","dropNow":"Drop your files","delTitle":"Finish moving","delAsk":"file(s) need browser permission to be moved. Continue and allow it.","noMove":"These files cannot be moved. Select them again with “Choose files” or open the folder.","remain":"Originals not deleted (still in place)","moved":"Moved","selected":"Selected","destPick":"Choose folder","destNone":"No folder chosen yet","noRule":"file(s) selected. No changes yet: enter what you want to do in step 2."},"fr":{"home":"Accueil","guide":"Guide","dev":"Message du développeur","intro":"Vos fichiers restent sur votre appareil. Vous vérifiez chaque changement avant de confirmer.","pickDir":"Ouvrir un dossier","pickFiles":"Choisir des fichiers","clear":"Choisir d’autres fichiers","old":"Ancien nom","ext":"Extension","size":"Taille","date":"Modifié","new":"Nouveau nom","status":"État","more":"Afficher plus","apply":"Renommer (déplacer)","zip":"Télécharger en ZIP","undo":"Annuler l’opération","stop":"Arrêter","ok":"OK","cancel":"Annuler","theme":"Changer de thème","empty":"Choisissez des fichiers ou un dossier.","total":"Total","change":"À modifier","bad":"Non valides","conflicts":"Conflits","s_ok":"Prêt","s_same":"Inchangé","s_invalid":"Nom non valide","s_conflict":"Conflit de noms","modeReal":"Les fichiers originaux seront renommés. Les sous-dossiers ne sont pas modifiés.","modeZip":"Les originaux restent intacts. Les copies renommées sont enregistrées.","modeUnsupported":"Ce navigateur permet seulement de télécharger des copies en ZIP.","warn":"Ne fermez pas la page et n’ouvrez pas ces fichiers avant la fin.","steps":"étapes","success":"Réussis","failure":"Échecs","rolled":"Les changements ont été annulés.","stuck":"Certains fichiers n’ont pas pu être rétablis. Vérifiez les noms ci-dessous.","e_stopped":"Opération arrêtée.","e_permission":"Autorisation absente ou retirée.","e_changed":"Un fichier a changé.","e_exists":"Ce nom existe déjà.","e_unknown":"L’opération a échoué.","tooBig":"Le ZIP est limité à 500 Mo.","zipDone":"ZIP créé. Originaux intacts.","cdn":"Une bibliothèque n’a pas été chargée. Rechargez la page.","prefix":"Préfixe","suffix":"Suffixe","find":"Rechercher","replace":"Remplacer par","matchCase":"Respecter la casse","remove":"Caractères à supprimer","trim":"Supprimer les espaces aux extrémités","collapse":"Réduire les espaces multiples","spaces":"Espaces","spaces_":"Conserver","spaces__":"Tiret bas","spaces_-":"Trait d’union","case":"Casse","case_":"Conserver","case_upper":"MAJUSCULES","case_lower":"minuscules","case_title":"Chaque Mot","case_first":"Première lettre","date_":"Aucune","date_modified":"Date de modification","date_custom":"Date choisie","customDate":"Date","format":"Format de date","format_iso":"AAAA-MM-JJ","format_dmy":"JJ-MM-AAAA","format_compact":"AAAAMMJJ","number":"Numérotation","number_":"Automatique","number_after":"Après","number_before":"Avant","start":"Début","step":"Pas","digits":"Chiffres","sep":"Séparateur","changeExt":"Changer l’extension (sans conversion)","newExt":"Nouvelle extension","guideText":"1. Choisissez un dossier ou des fichiers.\n2. Choisissez l’action.\n3. Copier ou Déplacer, puis un dossier.\n4. Vérifiez et confirmez.","h1":"Renommer des fichiers et le contenu de dossiers en lot","step1":"Choisissez vos fichiers","step2":"Que voulez-vous faire ?","step3":"Vérifiez et terminez","dDir":"Les fichiers du dossier","dFiles":"Un ou plusieurs fichiers","t_add":"Début ou fin","t_replace":"Remplacer des mots","t_number":"Numéroter","t_date":"Ajouter une date","t_case":"Casse","t_clean":"Nettoyer","t_adv":"Extension","reset":"Réinitialiser","example":"Exemple","t_name":"Nouveau nom","newName":"Nouveau nom (remplace l’ancien)","newNameHint":"Exemple : Photo","ascii":"Supprimer les caractères turcs","wait":"Opération en cours. Attendez ou arrêtez.","undoing":"Arrêt et annulation des changements…","kvkk":"Confidentialité","faq":"Questions fréquentes","q1":"Qu’est-ce que Dizgin ?","a1":"Dizgin est une application de bureau gratuite pour renommer des fichiers en lot.","q2":"Mes fichiers sont-ils envoyés en ligne ?","a2":"Non. Ils sont traités sur votre appareil.","q3":"Puis-je remplacer les anciens noms ?","a3":"Oui, avec « Nouveau nom ».","q4":"Sur quels ordinateurs ?","a4":"Sous Windows.","kvkkText":"Vos fichiers sont traités uniquement sur votre ordinateur. Les préférences sont enregistrées dans Dizgin.json.\n\nContact : arslanengin3175@mail.com","faqNav":"FAQ","menu":"Menu","devClose":"Fermer","alert":"fichier(s) posent problème. Corrigez pour continuer.","why_invalid":"Nom vide, trop long ou caractère interdit","why_conflict":"Ce nom serait identique à un autre","badChars":"Caractères interdits : \\ / : * ? \" < > |","d1":"1Engin-ARSLAN0.pdf","d2":"2Engin-ARSLAN1.pdf","d3":"3Engin-ARSLAN2.pdf","saveCopy":"Enregistrer les copies","saveIn":"Où enregistrer ?","optCopy":"Copier dans un nouveau dossier (recommandé)","optOrig":"Modifier les originaux (déplacer)","disclaimer":"Les originaux seront renommés directement. Une coupure ou une fermeture peut laisser des noms incomplets ou causer des pertes. La sauvegarde et la vérification relèvent de votre responsabilité. Le développeur n’est pas responsable des dommages.","accept":"J’ai lu et j’accepte","sign":"Cordialement,\nEngin ARSLAN","scrollTop":"Haut de page","devText":"Dizgin est un outil web pour renommer vos fichiers et dossiers de façon pratique, ordonnée et maîtrisée.\n\nPensé pour la simplicité, il facilite la gestion quotidienne des fichiers et vous fait gagner du temps.\n\nLa confidentialité et la sécurité sont des priorités. Les opérations se font autant que possible sur votre appareil.\n\nDizgin est gratuit. Partagez vos avis et les problèmes rencontrés.\n\nMerci d’avoir choisi Dizgin.","dropHint":"Astuce : glissez un dossier ici pour l’ouvrir, généralement sans demande d’autorisation de lecture.","thanksTitle":"Terminé","thanks":"Merci d’avoir utilisé Dizgin. Nous vous souhaitons une excellente journée.","mail":"Envoyer un e-mail","looseNote":"Les fichiers seront déplacés sous leurs nouveaux noms : après vérification des copies, les originaux sont supprimés définitivement. La sauvegarde relève de votre responsabilité.","dropNow":"Déposez vos fichiers","delTitle":"Terminer le déplacement","delAsk":"fichier(s) nécessitent une autorisation pour être déplacés. Continuez et autorisez.","noMove":"Ces fichiers ne peuvent pas être déplacés. Choisissez-les à nouveau ou ouvrez le dossier.","remain":"Originaux non supprimés","moved":"Déplacés","selected":"Sélectionnés","destPick":"Choisir un dossier","destNone":"Aucun dossier choisi","noRule":"fichier(s) sélectionné(s). Aucun changement : indiquez l’action à l’étape 2."},"es":{"home":"Inicio","guide":"Guía","dev":"Mensaje del desarrollador","intro":"Tus archivos no salen de tu dispositivo. Revisas cada cambio antes de confirmar.","pickDir":"Abrir carpeta","pickFiles":"Elegir archivos","clear":"Elegir otros archivos","old":"Nombre anterior","ext":"Extensión","size":"Tamaño","date":"Modificado","new":"Nombre nuevo","status":"Estado","more":"Ver más","apply":"Renombrar (mover)","zip":"Descargar ZIP","undo":"Deshacer","stop":"Detener","ok":"Aceptar","cancel":"Cancelar","theme":"Cambiar tema","empty":"Elige archivos o una carpeta.","total":"Total","change":"A cambiar","bad":"No válidos","conflicts":"Conflictos","s_ok":"Listo","s_same":"Sin cambios","s_invalid":"Nombre no válido","s_conflict":"Conflicto de nombres","modeReal":"Se renombrarán los archivos originales. Las subcarpetas no se modifican.","modeZip":"Los originales no cambian. Se guardan copias renombradas.","modeUnsupported":"Este navegador solo permite descargar copias en ZIP.","warn":"No cierres la página ni abras estos archivos hasta terminar.","steps":"pasos","success":"Correctos","failure":"Fallidos","rolled":"Se han revertido los cambios.","stuck":"Algunos archivos no se restauraron. Revisa los nombres.","e_stopped":"Operación detenida.","e_permission":"Permiso ausente o retirado.","e_changed":"Un archivo ha cambiado.","e_exists":"Ese nombre ya existe.","e_unknown":"La operación falló.","tooBig":"El ZIP está limitado a 500 MB.","zipDone":"ZIP creado. Originales intactos.","cdn":"No se cargó una biblioteca. Recarga la página.","prefix":"Prefijo","suffix":"Sufijo","find":"Buscar","replace":"Reemplazar por","matchCase":"Distinguir mayúsculas","remove":"Caracteres a quitar","trim":"Quitar espacios de los extremos","collapse":"Unir espacios repetidos","spaces":"Espacios","spaces_":"Conservar","spaces__":"Guion bajo","spaces_-":"Guion","case":"Mayúsculas y minúsculas","case_":"Conservar","case_upper":"MAYÚSCULAS","case_lower":"minúsculas","case_title":"Cada Palabra","case_first":"Primera letra","date_":"Ninguna","date_modified":"Fecha de modificación","date_custom":"Fecha elegida","customDate":"Fecha","format":"Formato de fecha","format_iso":"AAAA-MM-DD","format_dmy":"DD-MM-AAAA","format_compact":"AAAAMMDD","number":"Numeración","number_":"Automática","number_after":"Después","number_before":"Antes","start":"Inicio","step":"Paso","digits":"Dígitos","sep":"Separador","changeExt":"Cambiar extensión (no convierte)","newExt":"Extensión nueva","guideText":"1. Elige una carpeta o archivos.\n2. Elige la acción.\n3. Copiar o Mover y una carpeta.\n4. Revisa y confirma.","h1":"Renombra archivos y el contenido de carpetas por lotes","step1":"Elige tus archivos","step2":"¿Qué quieres hacer?","step3":"Revisa y termina","dDir":"Los archivos de la carpeta","dFiles":"Uno o varios archivos","t_add":"Inicio o final","t_replace":"Reemplazar palabras","t_number":"Numerar","t_date":"Añadir fecha","t_case":"Letras","t_clean":"Limpiar","t_adv":"Extensión","reset":"Restablecer","example":"Ejemplo","t_name":"Nombre nuevo","newName":"Nombre nuevo (sustituye al anterior)","newNameHint":"Ejemplo: Foto","ascii":"Quitar caracteres turcos","wait":"En proceso. Espera o detén.","undoing":"Deteniendo y revirtiendo cambios…","kvkk":"Privacidad","faq":"Preguntas frecuentes","q1":"¿Qué es Dizgin?","a1":"Dizgin es una aplicación de escritorio gratuita para renombrar archivos por lotes.","q2":"¿Se suben mis archivos?","a2":"No. Se procesan en tu dispositivo.","q3":"¿Puedo sustituir los nombres anteriores?","a3":"Sí, con «Nombre nuevo».","q4":"¿En qué equipos funciona?","a4":"En Windows.","kvkkText":"Tus archivos se procesan solo en tu equipo. Las preferencias se guardan en Dizgin.json.\n\nContacto: arslanengin3175@mail.com","faqNav":"FAQ","menu":"Menú","devClose":"Cerrar","alert":"archivo(s) con problemas. Corrígelos para continuar.","why_invalid":"Nombre vacío, demasiado largo o con caracteres no permitidos","why_conflict":"Ese nombre coincidiría con otro","badChars":"Caracteres no permitidos: \\ / : * ? \" < > |","d1":"1Engin-ARSLAN0.pdf","d2":"2Engin-ARSLAN1.pdf","d3":"3Engin-ARSLAN2.pdf","saveCopy":"Guardar copias","saveIn":"¿Dónde guardar?","optCopy":"Copiar a una carpeta nueva (recomendado)","optOrig":"Cambiar los originales (mover)","disclaimer":"Los originales se renombrarán directamente. Un corte o un cierre puede dejar nombres a medias o causar pérdidas. Hacer copia de seguridad y revisar es tu responsabilidad. El desarrollador no responde por daños.","accept":"He leído y acepto","sign":"Un saludo,\nEngin ARSLAN","scrollTop":"Volver arriba","devText":"Dizgin es una herramienta web para renombrar archivos y carpetas de forma práctica, ordenada y controlada.\n\nDiseñada para ser sencilla, facilita la gestión diaria de archivos y te ahorra tiempo.\n\nLa privacidad y la seguridad son prioridades. Las operaciones se realizan en tu dispositivo siempre que es posible.\n\nDizgin es gratuito. Comparte tus opiniones y problemas.\n\nGracias por elegir Dizgin.","dropHint":"Consejo: arrastra una carpeta aquí para abrirla, normalmente sin la pregunta de permiso de lectura.","thanksTitle":"Completado","thanks":"Gracias por usar Dizgin. Te deseamos una excelente jornada.","mail":"Enviar un correo","looseNote":"Los archivos se moverán con sus nombres nuevos: tras comprobar las copias, los originales se eliminan definitivamente. Hacer copia de seguridad es tu responsabilidad.","dropNow":"Suelta tus archivos","delTitle":"Terminar el traslado","delAsk":"archivo(s) necesitan permiso del navegador para moverse. Continúa y permítelo.","noMove":"Estos archivos no se pueden mover. Vuelve a elegirlos o abre la carpeta.","remain":"Originales no borrados","moved":"Movidos","selected":"Seleccionados","destPick":"Elegir carpeta","destNone":"Aún no hay carpeta","noRule":"archivo(s) seleccionado(s). Sin cambios: indica qué hacer en el paso 2."}}""")

class Stopped(Exception): pass

# --- Adlandırma motoru -------------------------------------------------------
def fold(n): return unicodedata.normalize("NFC", n).upper()
def upper(s): return s.replace("i", "İ").replace("ı", "I").upper()
def lower(s): return s.replace("İ", "i").replace("I", "ı").lower()

def invalid(n):
    """Windows ile uyumsuz adlar denetlendi."""
    return (not n or n in (".", "..") or bool(re.search(r'[<>:"/\\|?*\x00-\x1f]', n)) or n[-1] in ". "
            or bool(re.match(r"(con|prn|aux|nul|com[1-9¹²³]|lpt[1-9¹²³])\s*(\.|$)", n, re.I)) or len(n.encode()) > 255)

def number(value, default):
    try: return int(value)
    except ValueError: return default

def rename(name, r, index, mtime):
    """Kurallar sırayla uygulandı."""
    original = unicodedata.normalize("NFC", name)
    stem, ext = os.path.splitext(original)
    stem = r.get("newName") or stem
    for ch in r.get("remove", ""): stem = stem.replace(ch, "")
    if r.get("trim"): stem = stem.strip()
    if r.get("collapse"): stem = re.sub(" {2,}", " ", stem)
    if r.get("spaces"): stem = stem.replace(" ", r["spaces"])
    case = r.get("case")
    if case == "upper": stem = upper(stem)
    elif case == "lower": stem = lower(stem)
    elif case == "title": stem = re.sub(r"(^|[\s_-])([^\W\d_])", lambda m: m[1] + upper(m[2]), lower(stem))
    elif case == "first": stem = upper(stem[:1]) + lower(stem[1:])
    if r.get("date"):
        try: day = datetime.date.fromisoformat(r.get("customDate", "")) if r["date"] == "custom" else None
        except ValueError: day = None
        day = day or datetime.date.fromtimestamp(mtime)
        stem += "_" + day.strftime({"dmy": "%d-%m-%Y", "compact": "%Y%m%d"}.get(r.get("format"), "%Y-%m-%d"))
    stem = r.get("prefix", "") + stem + r.get("suffix", "")
    pos = r.get("number") or ("before" if r.get("newName") else "")
    if pos:
        n = str(number(r.get("start"), 1) + index * number(r.get("step"), 1)).zfill(min(number(r.get("digits"), 3), 12))
        sep = r.get("sep", "_") if r.get("number") else "-"
        stem = n + sep + stem if pos == "before" else stem + sep + n
    if r.get("find"):
        stem = re.sub(re.escape(r["find"]), lambda m: r.get("replace", ""), stem, flags=0 if r.get("matchCase") else re.I)
    if r.get("ascii"): stem = stem.translate(str.maketrans("çğıöşüÇĞİÖŞÜâîûÂÎÛ", "cgiosuCGIOSUaiuAIU"))
    if r.get("changeExt"): ext = "." + r["newExt"].lstrip(".") if r.get("newExt") else ""
    result = stem + ext
    return name if result == original else result

def plan(items, rules, existing=()):
    """Ön izleme hazırlandı: (dosya, yeni ad, durum)."""
    index, rows = 0, []
    for f in items:
        new = f["name"]
        if f["on"]:
            new = rename(f["name"], rules, index, f["mtime"]); index += 1
        rows.append([f, new, "same"])
    moving = {fold(f["name"]) for f, new, _ in rows if new != f["name"]}
    taken = {fold(n) for n in existing if fold(n) not in moving} | {fold(f["name"]) for f, new, _ in rows if f["on"] and new == f["name"]}
    targets = [fold(new) for f, new, _ in rows if new != f["name"]]
    for row in rows:
        f, new, _ = row
        if new != f["name"]:
            row[2] = "invalid" if invalid(new) else "conflict" if targets.count(fold(new)) > 1 or fold(new) in taken else "ok"
    return rows

# --- Güvenli dosya işlemleri -------------------------------------------------
def unchanged(f):
    s = os.stat(f["path"])
    if (s.st_size, s.st_mtime_ns) != (f["size"], f["ns"]): raise OSError("changed: " + f["name"])

def safe_rename(a, b):
    if os.path.lexists(b): raise FileExistsError(b)
    os.rename(a, b)

def rename_in_place(jobs, stop, progress):
    """İki aşamalı adlandırma yapıldı; hata veya durdurmada geri alındı. jobs: (eski_yol, yeni_yol)"""
    done = []
    temps = [os.path.join(os.path.dirname(a), f"~dzg-{uuid.uuid4().hex[:6]}~{os.path.basename(a)}") for a, _ in jobs]
    steps = [(a, t) for (a, _), t in zip(jobs, temps)] + [(t, b) for (_, b), t in zip(jobs, temps)]
    try:
        for i, (a, b) in enumerate(steps):
            if stop.is_set(): raise Stopped
            safe_rename(a, b); done.append((a, b)); progress((i + 1) / len(steps))
    except Exception as error:
        stuck = []
        for a, b in reversed(done):
            try: safe_rename(b, a)
            except OSError: stuck.append(b)
        return error, stuck
    return None, []

def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""): h.update(block)
    return h.digest()

def transfer(rows, dest, move, stop, progress):
    """Kopyalandı ve doğrulandı; taşımada asıllar en son silindi. Dönüş: (klasör, hata, kalanlar)"""
    n = 1
    while True:
        folder = os.path.join(dest, OUTPUT + (f" ({n})" if n > 1 else ""))
        try: os.mkdir(folder); break
        except FileExistsError: n += 1
    created = []
    try:
        for i, (f, new, _) in enumerate(rows):
            unchanged(f)
            target = os.path.join(folder, new)
            with open(f["path"], "rb") as src, open(target, "xb") as out:
                created.append(target)
                for block in iter(lambda: src.read(1 << 20), b""):
                    if stop.is_set(): raise Stopped
                    out.write(block)
            shutil.copystat(f["path"], target)
            if digest(target) != digest(f["path"]): raise OSError("verify: " + new)
            if stop.is_set(): raise Stopped
            progress((i + 1) / len(rows))
    except Exception as error:
        left = []
        for path in created:
            try: os.remove(path)
            except OSError: left.append(path)
        try: os.rmdir(folder)
        except OSError: pass
        return folder, error, left
    left = []
    if move:
        for f, _, _ in rows:
            try: unchanged(f); os.remove(f["path"])
            except OSError: left.append(f["path"])
    return folder, None, left

def center(w, width, height):
    """Pencere ekranın yatay ve dikey ortasına yerleştirildi."""
    sw, sh = w.winfo_screenwidth(), w.winfo_screenheight()
    width, height = min(width, sw - 40), min(height, sh - 80)
    w.geometry(f"{width}x{height}+{(sw - width) // 2}+{max((sh - height) // 2 - 20, 0)}")

GUIDE = {
 "tr": [("Başlamadan önce", "Önemli dosyalarınızın yedeğini alın ve ilk denemeyi kopya dosyalarla yapın."),
  ("1. Dosyaları seçin", "“Klasör aç” klasördeki tüm dosyaları listeler. “Dosya ekle” yalnızca seçtiklerinizi alır. Alt klasörler dahil edilmez."),
  ("2. Kuralı belirleyin", "Açılır listeden işlemi seçin. Örnek: “Yeni ad ver” alanına Tatil yazarsanız 001-Tatil, 002-Tatil oluşur. Birden fazla kural birlikte kullanılabilir."),
  ("3. Kontrol edin", "Eski ve yeni adları karşılaştırın. Kırmızı satır varsa kuralı değiştirin ya da o dosyanın işaretini kaldırın."),
  ("Kopyalama ve taşıma", "Kopyala: asıllar yerinde kalır.\nTaşı: kopyalar doğrulandıktan sonra asıllar kalıcı olarak silinir.\nİki durumda da hedef klasörü siz seçersiniz; kopyalar “Dizgin - Engin ARSLAN” klasörüne yazılır.\nTaşımada hedef olarak dosyaların kendi klasörünü seçerseniz adlar yerinde değişir."),
  ("Durdurma ve geri alma", "İşlem sırasında “Durdur” yapılanları geri alır. “Geri al” yalnızca yerinde yapılan son adlandırma için görünür.")],
 "en": [("Before you start", "Back up important files and try with copies first."),
  ("1. Choose files", "“Open folder” lists every file in it. “Add files” takes only your selection. Subfolders are not included."),
  ("2. Set the rule", "Pick an action from the list. Typing Holiday under “New name” gives 001-Holiday, 002-Holiday. Rules can be combined."),
  ("3. Check", "Compare old and new names. For red rows, change the rule or untick the file."),
  ("Copy and move", "Copy keeps the originals. Move deletes them permanently after the copies are verified. You choose the target folder. Choosing the files’ own folder when moving renames them in place."),
  ("Stop and undo", "“Stop” reverts the running operation. “Undo” appears only after an in-place rename.")],
 "fr": [("Avant de commencer", "Sauvegardez vos fichiers importants."), ("1. Choisir", "Ouvrez un dossier ou ajoutez des fichiers."), ("2. Règle", "Choisissez l’action et remplissez les champs."), ("3. Vérifier", "Corrigez les lignes rouges."), ("Copier et déplacer", "Copier garde les originaux. Déplacer les supprime après vérification."), ("Arrêter et annuler", "« Arrêter » annule l’opération en cours. L’annulation n’existe que pour un renommage sur place.")],
 "es": [("Antes de empezar", "Haz copia de tus archivos importantes."), ("1. Elegir", "Abre una carpeta o añade archivos."), ("2. Regla", "Elige la acción y completa los campos."), ("3. Revisar", "Corrige las filas rojas."), ("Copiar y mover", "Copiar conserva los originales. Mover los borra tras verificar."), ("Detener y deshacer", "«Detener» revierte la operación. Deshacer solo existe al renombrar en el mismo lugar.")]}

# --- Arayüz ------------------------------------------------------------------
TABS = {"name": ["newName"], "add": ["prefix", "suffix"], "replace": ["find", "replace", "matchCase"],
        "number": ["number", "start", "digits", "step", "sep"], "date": ["date", "customDate", "format"],
        "case": ["case"], "clean": ["ascii", "trim", "collapse", "spaces", "remove"], "adv": ["changeExt", "newExt"]}
CHOICES = {"spaces": ["", "_", "-"], "case": ["", "upper", "lower", "title", "first"], "date": ["", "modified", "custom"],
           "format": ["iso", "dmy", "compact"], "number": ["", "after", "before"]}
CHECKS = {"matchCase", "ascii", "trim", "collapse", "changeExt"}
DEFAULTS = {"start": "1", "digits": "3", "step": "1", "sep": "_", "format": "iso"}

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        try:
            with open(CONFIG, encoding="utf-8") as fh: self.cfg = json.load(fh)
        except (OSError, ValueError): self.cfg = {}
        self.items, self.dest, self.last, self.busy = [], None, None, False
        self.stop, self.events = threading.Event(), queue.Queue()
        self.title("Dizgin - Engin ARSLAN"); center(self, 1180, 720); self.minsize(980, 600)
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.new_vars(); self.build()

    def t(self, key): return TEXTS.get(self.cfg.get("lang", "tr"), TEXTS["tr"]).get(key, key)

    def save_cfg(self, **values):
        self.cfg.update(values)
        try:
            with open(CONFIG, "w", encoding="utf-8") as fh: json.dump(self.cfg, fh)
        except OSError: pass

    def new_vars(self):
        self.mode = tk.StringVar(value="copy")
        self.vars = {k: tk.BooleanVar() if k in CHECKS else tk.StringVar(value=DEFAULTS.get(k, "")) for ks in TABS.values() for k in ks}
        for v in self.vars.values(): v.trace_add("write", lambda *_: self.refresh())

    def build(self):
        """Arayüz seçili dil ve temaya göre kuruldu."""
        if self.busy: return  # İşlem sürerken arayüz yeniden kurulmadı.
        for w in self.winfo_children(): w.destroy()
        dark = self.cfg.get("theme") == "dark"
        bg, card, fg = ("#0e1719", "#172427", "#e5eeee") if dark else ("#eef2f3", "#ffffff", "#17252a")
        self.colors, brand = (bg, card, fg), "#0b6e69"
        self.configure(bg=bg)
        s = ttk.Style(self); s.theme_use("clam")
        s.configure(".", background=bg, foreground=fg, fieldbackground=card, font=("Segoe UI", 10))
        s.configure("TButton", padding=(10, 6), background=card)
        s.configure("Accent.TButton", background=brand, foreground="#fff")
        s.map("Accent.TButton", background=[("disabled", "#8aa5a3"), ("active", "#095a56")])
        s.map("TButton", background=[("active", "#9fd0cb")])
        s.configure("Treeview", background=card, fieldbackground=card, foreground=fg, rowheight=26)
        s.map("TCombobox", fieldbackground=[("readonly", card)])
        s.configure("H.TLabel", font=("Segoe UI", 18, "bold"), foreground="#48bfb4" if dark else brand)
        button = lambda parent, key, cmd, **kw: ttk.Button(parent, text=self.t(key), command=cmd, **kw)

        top = ttk.Frame(self, padding=10); top.pack(fill="x")
        ttk.Label(top, text="Dizgin", style="H.TLabel").pack(side="left")
        ttk.Button(top, text="☀" if dark else "☾", width=3, command=lambda: (self.save_cfg(theme="light" if dark else "dark"), self.build())).pack(side="right")
        lang = ttk.Combobox(top, values=["tr", "en", "fr", "es"], width=4, state="readonly")
        lang.set(self.cfg.get("lang", "tr")); lang.pack(side="right", padx=6)
        lang.bind("<<ComboboxSelected>>", lambda e: (self.save_cfg(lang=lang.get()), self.build()))
        for key, cmd in (("kvkk", lambda: self.info("kvkk", self.t("kvkkText"))), ("faqNav", self.faq), ("guide", self.guide)):
            button(top, key, cmd).pack(side="right", padx=2)
        ttk.Label(self, text=self.t("h1"), padding=(10, 0)).pack(anchor="w")

        self.bottombar = bottom = ttk.Frame(self, padding=10); bottom.pack(side="bottom", fill="x")
        if not self.cfg.get("devHidden"): button(bottom, "dev", self.developer).pack(side="left")
        for name, url in reversed(LINKS.items()):
            ttk.Button(bottom, text=name, command=lambda u=url: webbrowser.open(u)).pack(side="right", padx=2)

        # İlerleme alanı yalnızca işlem sürerken gösterildi.
        self.progress = ttk.Frame(self, padding=(10, 4))
        self.stopbtn = button(self.progress, "stop", self.stop.set); self.stopbtn.pack(side="left")
        self.percent = ttk.Label(self.progress, text="0%", width=6); self.percent.pack(side="right")
        self.bar = ttk.Progressbar(self.progress, maximum=1); self.bar.pack(side="left", fill="x", expand=True, padx=8)

        # Birinci ekran: yalnızca dosya seçimi
        self.step1 = ttk.Frame(self)
        card = ttk.Frame(self.step1); card.place(relx=.5, rely=.45, anchor="center", width=420)
        ttk.Label(card, text="1. " + self.t("step1"), style="H.TLabel", anchor="center").pack(fill="x", pady=12)
        self.pickers = [button(card, "pickDir", self.pick_folder, style="Accent.TButton"), button(card, "pickFiles", self.pick_files)]
        for b in self.pickers: b.pack(fill="x", pady=4, ipady=8)
        self.undo = button(card, "undo", self.run_undo)

        # İkinci ekran: 2 ve 3. adımlar birlikte
        self.work = ttk.Frame(self)
        action = ttk.Frame(self.work, padding=(10, 0)); action.pack(side="bottom", fill="x")
        row = ttk.Frame(action); row.pack(fill="x")
        ttk.Label(row, text=self.t("saveIn")).pack(side="left")
        for value, key in (("copy", "optCopy"), ("move", "optOrig")):
            ttk.Radiobutton(row, text=self.t(key), value=value, variable=self.mode, command=self.pick_mode).pack(side="left", padx=8)
        self.destbtn = button(row, "destPick", self.pick_dest); self.destbtn.pack(side="right")
        self.destlabel = ttk.Label(row); self.destlabel.pack(side="right", padx=8)
        row = ttk.Frame(action); row.pack(fill="x", pady=6)
        self.apply = button(row, "apply", self.run, style="Accent.TButton")
        self.back = button(row, "clear", self.reset); self.back.pack(side="right")
        self.pickers.append(self.back)

        body = ttk.Frame(self.work, padding=10); body.pack(fill="both", expand=True)
        left = ttk.Frame(body, width=370); left.pack(side="left", fill="y"); left.pack_propagate(False)
        ttk.Label(left, text="2. " + self.t("step2")).pack(anchor="w", pady=(8, 2))
        book = ttk.Notebook(left); book.pack(fill="both", expand=True)
        menu = ttk.Combobox(left, state="readonly", values=[self.t("t_" + k) for k in TABS]); menu.current(0)
        menu.pack(before=book, fill="x"); menu.bind("<<ComboboxSelected>>", lambda e: book.select(menu.current()))
        s.layout("No.TNotebook.Tab", []); book.configure(style="No.TNotebook")
        for tab, keys in TABS.items():
            page = ttk.Frame(book, padding=8); book.add(page)
            for key in keys:
                if key in CHECKS: ttk.Checkbutton(page, text=self.t(key), variable=self.vars[key]).pack(anchor="w", pady=3); continue
                ttk.Label(page, text=self.t(key) + (" (YYYY-MM-DD)" if key == "customDate" else "")).pack(anchor="w")
                if key in CHOICES:
                    labels = [self.t(f"{key}_{v}") for v in CHOICES[key]]
                    box = ttk.Combobox(page, values=labels, state="readonly"); box.current(CHOICES[key].index(self.vars[key].get()))
                    box.bind("<<ComboboxSelected>>", lambda e, b=box, k=key: self.vars[k].set(CHOICES[k][b.current()]))
                else: box = ttk.Entry(page, textvariable=self.vars[key])
                box.pack(fill="x", pady=(0, 6))
        button(left, "reset", lambda: (self.new_vars(), self.build())).pack(fill="x", pady=4)

        right = ttk.Frame(body, padding=(10, 0, 0, 0)); right.pack(side="left", fill="both", expand=True)
        ttk.Label(right, text="3. " + self.t("step3")).pack(anchor="w")
        self.summary = ttk.Label(right); self.summary.pack(anchor="w", pady=(0, 4))
        self.tree = ttk.Treeview(right, columns=("on", "old", "new", "status"), show="headings")
        for col, text, width in (("on", "✓", 36), ("old", self.t("old"), 250), ("new", self.t("new"), 250), ("status", self.t("status"), 150)):
            self.tree.heading(col, text=text); self.tree.column(col, width=width, stretch=col != "on")
        self.tree.heading("on", command=self.toggle_all)
        self.tree.tag_configure("bad", background="#fde2e1", foreground="#8a1210")
        scroll = ttk.Scrollbar(right, command=self.tree.yview); scroll.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scroll.set); self.tree.pack(fill="both", expand=True)
        self.tree.bind("<ButtonRelease-1>", self.toggle)
        self.refresh()

    # --- Ön izleme ---
    def in_place(self):
        try: return self.mode.get() == "move" and bool(self.dest and self.items) and all(os.path.samefile(os.path.dirname(f["path"]), self.dest) for f in self.items if f["on"])
        except OSError: return False

    def refresh(self):
        if not hasattr(self, "tree") or not self.tree.winfo_exists(): return
        existing = []
        if self.in_place():
            try: existing = os.listdir(self.dest)
            except OSError: self.dest = None
        self.rows = plan(self.items, {k: v.get() for k, v in self.vars.items()}, existing)
        top = self.tree.yview()[0]; self.tree.delete(*self.tree.get_children())
        for i, (f, new, status) in enumerate(self.rows):
            bad = status in ("invalid", "conflict")
            self.tree.insert("", "end", iid=str(i), values=("☑" if f["on"] else "☐", f["name"], new, self.t("s_" + status)), tags=("bad",) if bad else ())
        self.tree.yview_moveto(top)
        count = lambda x: sum(r[2] == x for r in self.rows)
        selected = sum(f["on"] for f in self.items)
        if count("ok") or count("invalid") or count("conflict"):
            text = " | ".join(f"{self.t(k)}: {v}" for k, v in (("total", len(self.items)), ("selected", selected), ("change", count("ok")), ("bad", count("invalid")), ("conflicts", count("conflict"))))
        else: text = f"{selected} {self.t('noRule')}" if self.items else self.t("empty")
        self.summary.config(text=text)
        ready = count("ok") and not count("invalid") and not count("conflict") and self.dest and not self.busy
        self.apply.config(state="normal" if ready else "disabled", text=self.t("apply" if self.mode.get() == "move" else "saveCopy"))
        # Yalnızca o an kullanılabilen ekran ve butonlar gösterildi.
        screen, other = (self.work, self.step1) if self.items else (self.step1, self.work)
        other.pack_forget(); screen.pack(fill="both", expand=True)
        for widget in (self.apply, self.undo, self.progress): widget.pack_forget()
        if self.busy: self.progress.pack(side="bottom", fill="x", after=self.bottombar)
        else:
            self.apply.pack(side="left")
            if self.last: self.undo.pack(fill="x", pady=4)
        self.destlabel.config(text=self.dest or self.t("destNone"))

    def toggle(self, event):
        row = self.tree.identify_row(event.y)
        if row and self.tree.identify_column(event.x) == "#1" and not self.busy:
            f = self.rows[int(row)][0]; f["on"] = not f["on"]; self.refresh()

    def toggle_all(self):
        value = not all(f["on"] for f in self.items)
        for f in self.items: f["on"] = value
        self.refresh()

    # --- Seçimler ---
    def add(self, paths):
        known = {f["path"] for f in self.items}
        for path in map(os.path.abspath, paths):
            if path in known or os.path.islink(path) or not os.path.isfile(path): continue
            s = os.stat(path)
            self.items.append(dict(path=path, name=os.path.basename(path), size=s.st_size, ns=s.st_mtime_ns, mtime=s.st_mtime, on=True))
        self.last = None; self.refresh()

    def pick_folder(self):
        folder = filedialog.askdirectory(parent=self)
        if not folder: return
        try: names = sorted(os.listdir(folder), key=str.lower)
        except OSError: return self.info("failure", self.t("e_permission"))
        self.items = []; self.add(os.path.join(folder, n) for n in names)

    def pick_files(self): self.add(filedialog.askopenfilenames() or [])

    def pick_dest(self):
        folder = filedialog.askdirectory(mustexist=True)
        if folder: self.dest = os.path.abspath(folder); self.refresh()

    def pick_mode(self):
        if self.mode.get() == "move" and not self.ask(self.t("optOrig"), self.t("looseNote")):
            self.mode.set("copy")
        self.refresh()

    def reset(self):
        self.items, self.dest, self.last = [], None, None
        self.new_vars(); self.build()

    # --- İşlem ---
    def start(self, work, done):
        self.busy = True; self.stop.clear()
        for w in [*self.pickers, self.destbtn]: w.config(state="disabled")
        self.refresh(); self.grab_set()
        def task():
            try: result = work(lambda p: self.events.put(p))
            except Exception as error: result = error
            self.events.put(("done", result))
        threading.Thread(target=task, daemon=False).start()
        def poll():
            while not self.events.empty():
                event = self.events.get()
                if isinstance(event, tuple):
                    self.busy = False; self.grab_release(); done(event[1]); return
                self.bar["value"] = event; self.percent.config(text=f"{event:.0%}")
            self.after(60, poll)
        poll()

    def finish(self, message, undo=None):
        """Ekran sıfırlandı ve teşekkür mesajı gösterildi."""
        self.reset(); self.last = undo; self.refresh()
        self.info("thanksTitle", f"{message}\n\n{self.t('thanks')}")

    def failed(self, error, left):
        key = "e_stopped" if isinstance(error, Stopped) else "e_permission" if isinstance(error, PermissionError) else "e_unknown"
        text = self.t(key) + "\n" + (self.t("stuck") + "\n" + "\n".join(left[:20]) if left else self.t("rolled"))
        self.items, self.last = [], None; self.build(); self.info("failure", text)

    def renamed(self, jobs, undoing=False):
        def done(result):
            if isinstance(result, Exception): return self.failed(result, [])
            error, stuck = result
            if error: return self.failed(error, stuck)
            self.finish(f"{self.t('success')}: {len(jobs)}", None if undoing else [(b, a) for a, b in jobs])
        self.start(lambda progress: rename_in_place(jobs, self.stop, progress), done)

    def run(self):
        move = self.mode.get() == "move"
        if not self.ask(self.t("apply" if move else "saveCopy"), self.t("warn")): return
        if self.in_place():
            return self.renamed([(f["path"], os.path.join(self.dest, new)) for f, new, status in self.rows if status == "ok"])
        rows, dest = [r for r in self.rows if r[0]["on"]], self.dest
        def done(result):
            if isinstance(result, Exception): return self.failed(result, [])
            folder, error, left = result
            if error: return self.failed(error, left)
            message = f"{self.t('moved' if move else 'success')}: {len(rows) - len(left)}\n{folder}"
            if left: message += f"\n{self.t('remain')}:\n" + "\n".join(left[:20])
            self.finish(message)
        self.start(lambda progress: transfer(rows, dest, move, self.stop, progress), done)

    def run_undo(self):
        if self.ask(self.t("undo"), self.t("warn")): self.renamed(self.last, True)

    def close(self):
        if self.busy: self.info("apply", self.t("wait"))
        else: self.destroy()

    # --- Pencereler ---
    def ask(self, title, text):
        """Onay penceresi ekranın ortasında açıldı."""
        bg, card, fg = self.colors
        w = tk.Toplevel(self, bg=card); w.title(title); w.transient(self); w.resizable(False, False)
        answer = tk.BooleanVar(value=False)
        tk.Label(w, text=text, bg=card, fg=fg, wraplength=420, justify="left", padx=20, pady=20).pack(expand=True)
        foot = tk.Frame(w, bg=card); foot.pack(fill="x", padx=12, pady=12)
        ttk.Button(foot, text=self.t("ok"), style="Accent.TButton", command=lambda: (answer.set(True), w.destroy())).pack(side="right")
        ttk.Button(foot, text=self.t("cancel"), command=w.destroy).pack(side="right", padx=6)
        w.bind("<Escape>", lambda e: w.destroy())
        w.update_idletasks(); center(w, 480, max(w.winfo_reqheight(), 190))
        w.wait_visibility(); w.grab_set(); self.wait_window(w)
        return answer.get()

    def guide(self):
        """Bölümlü kullanım rehberi gösterildi."""
        w, box, foot = self.window("guide", "", 720, 580)
        box.tag_configure("title", font=("Segoe UI", 13, "bold"), foreground="#48bfb4" if self.cfg.get("theme") == "dark" else "#0b6e69", spacing1=14, spacing3=6)
        box.tag_configure("body", lmargin1=14, lmargin2=14, spacing2=3)
        for title, body in GUIDE[self.cfg.get("lang", "tr")]:
            box.insert("end", title + "\n", "title"); box.insert("end", body + "\n", "body")
        box.config(state="disabled")
        ttk.Button(foot, text=self.t("ok"), command=w.destroy).pack(side="right")

    def window(self, key, text, width=520, height=440):
        bg, card, fg = self.colors
        w = tk.Toplevel(self, bg=card); w.title(self.t(key)); w.transient(self); center(w, width, height)
        foot = tk.Frame(w, bg=card); foot.pack(side="bottom", fill="x", padx=12, pady=10)
        box = tk.Text(w, wrap="word", bg=card, fg=fg, relief="flat", padx=20, pady=16, font=("Segoe UI", 10))
        box.insert("1.0", text); box.pack(fill="both", expand=True)
        w.bind("<Escape>", lambda e: w.destroy())
        return w, box, foot

    def info(self, key, text):
        w, box, foot = self.window(key, text); box.config(state="disabled")
        ttk.Button(foot, text=self.t("ok"), command=w.destroy).pack(side="right")
        w.grab_set()

    def faq(self):
        self.info("faq", "\n\n".join(f"{self.t(f'q{i}')}\n{self.t(f'a{i}')}" for i in range(1, 5)))

    def developer(self):
        """Dışarı tıklanınca kapandı; "Kapat" seçilirse bir daha gösterilmedi."""
        w, box, foot = self.window("dev", self.t("devText") + "\n\n")
        box.tag_configure("sign", justify="right", font=("Segoe UI", 10, "bold"))
        box.insert("end", self.t("sign"), "sign"); box.config(state="disabled")
        for name, url in LINKS.items():
            ttk.Button(foot, text=name, width=9, command=lambda u=url: webbrowser.open(u)).pack(side="left")
        ttk.Button(foot, text=self.t("devClose"), command=lambda: (self.save_cfg(devHidden=True), w.destroy(), self.build())).pack(side="right")
        w.focus_force()
        w.bind("<FocusOut>", lambda e: w.after(100, lambda: w.winfo_exists() and w.focus_displayof() is None and w.destroy()))
        self.bind_all("<Button-1>", lambda e: w.winfo_exists() and e.widget.winfo_toplevel() is self and w.destroy(), add="+")

if __name__ == "__main__":
    App().mainloop()
