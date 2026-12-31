/* Synchronisation de ton suivi entre tes appareils (téléphone, ordinateur).
   Les données restent sur chaque appareil (localStorage) ; une copie est rangée dans un dépôt GitHub PRIVÉ,
   avec un jeton que tu crées toi-même et que tu saisis une fois sur chaque appareil (page « Synchronisation »).
   Rien de tout cela ne passe par le dépôt public du site. Écrit en JavaScript simple pour les vieux Safari. */
(function () {
  'use strict';
  var CONF = 'atelier-sync', T = 'atelier-sync-t', INFO = 'atelier-sync-info', FICHIER = 'etat.json';
  // Ce qui est synchronisé : le suivi sportif, les listes et notes (appli d'origine), la lecture et les défis de dessin.
  var CLES = ['cap-oleron-1', 'atelier-lecture', 'atelier-dessin'];
  var ls;
  try { ls = window.localStorage; } catch (e) { return; }
  if (!ls || !window.fetch) return;
  var brut = Storage.prototype.setItem;
  var ecrit = function (k, v) { try { brut.call(ls, k, v); } catch (e) {} };
  var conf = function () { try { var c = JSON.parse(ls.getItem(CONF) || 'null'); return c && c.depot && c.jeton ? c : null; } catch (e) { return null; } };
  var info = function (o) { var i = {}; try { i = JSON.parse(ls.getItem(INFO) || '{}') || {}; } catch (e) {} for (var k in o) i[k] = o[k]; ecrit(INFO, JSON.stringify(i)); };

  function b64(s) {
    var o = '', b = new TextEncoder().encode(s);
    for (var i = 0; i < b.length; i += 0x8000) o += String.fromCharCode.apply(null, b.subarray(i, i + 0x8000));
    return btoa(o);
  }
  function deb64(s) {
    var o = atob(s.replace(/\s/g, '')), b = new Uint8Array(o.length);
    for (var i = 0; i < o.length; i++) b[i] = o.charCodeAt(i);
    return new TextDecoder().decode(b);
  }
  function api(c, methode, corps) {
    return fetch('https://api.github.com/repos/' + c.depot + '/contents/' + FICHIER, {
      method: methode,
      cache: 'no-store',
      headers: { Authorization: 'Bearer ' + c.jeton, Accept: 'application/vnd.github+json' },
      body: corps ? JSON.stringify(corps) : undefined
    });
  }

  var sha = null, enCours = false, attente = 0, sale = false;
  // Tant que la première récupération n'est pas faite, une écriture de la page (cache, mise en forme) ne doit pas
  // faire passer l'appareil pour plus récent que la copie distante : on la note et on décide après.
  var pret = false, notee = false, recharge = false;

  /** Lit la copie distante : { t, cles, sha } ou null si elle n'existe pas encore. */
  function lis(c) {
    return api(c, 'GET').then(function (r) {
      if (r.status === 404) return null;
      if (!r.ok) throw new Error('lecture ' + r.status);
      return r.json().then(function (j) {
        sha = j.sha;
        var d = JSON.parse(deb64(j.content || ''));
        return { t: +d.t || 0, cles: d.cles || {} };
      });
    });
  }

  /** Récupère la copie distante si elle est plus récente que celle de l'appareil, puis recharge la page. */
  function tire(forcer) {
    var c = conf();
    if (!c || enCours) return Promise.resolve(false);
    enCours = true;
    return lis(c).then(function (d) {
      enCours = false;
      var local = +ls.getItem(T) || 0;
      if (!d) { if (CLES.some(function (k) { return ls.getItem(k) !== null; })) pousse(); return false; }
      if (d.t > local && !sale) {
        CLES.forEach(function (k) { if (typeof d.cles[k] === 'string') ecrit(k, d.cles[k]); });
        ecrit(T, String(d.t));
        info({ tire: Date.now(), erreur: '' });
        if (!sessionStorage.getItem('atelier-sync-recharge')) {
          sessionStorage.setItem('atelier-sync-recharge', '1');
          recharge = true;
          location.reload();
        }
        return true;
      }
      if (d.t < local) pousse();
      info({ vu: Date.now(), erreur: '' });
      return false;
    }).catch(function (e) { enCours = false; info({ erreur: String(e.message || e) }); return false; });
  }

  /** Envoie l'état de l'appareil vers la copie distante. */
  function pousse() {
    var c = conf();
    if (!c) return;
    clearTimeout(attente);
    attente = setTimeout(function () {
      var t = +ls.getItem(T) || Date.now(), cles = {};
      CLES.forEach(function (k) { var v = ls.getItem(k); if (v !== null) cles[k] = v; });
      var envoi = function (s) {
        return api(c, 'PUT', { message: 'Synchronisation', content: b64(JSON.stringify({ t: t, cles: cles })), sha: s || undefined });
      };
      var fini = function (r) {
        if (!r.ok) throw new Error('envoi ' + r.status);
        return r.json().then(function (j) { sha = j.content && j.content.sha; sale = false; info({ pousse: Date.now(), erreur: '' }); });
      };
      envoi(sha).then(function (r) {
        // La copie distante a changé entre-temps : on relit sa version, et on n'écrase que si l'appareil est plus récent.
        if (r.status === 409 || r.status === 422) {
          return lis(c).then(function (d) {
            if (d && d.t > t) { sale = false; return tire(); }
            return envoi(sha).then(fini);
          });
        }
        return fini(r);
      }).catch(function (e) { info({ erreur: String(e.message || e) }); });
    }, 1500);
  }

  // Chaque écriture d'une donnée suivie marque l'appareil comme plus récent et programme un envoi.
  Storage.prototype.setItem = function (k, v) {
    brut.call(this, k, v);
    if (this === ls && CLES.indexOf(k) >= 0 && conf()) {
      if (!pret) { notee = true; return; }
      sale = true;
      brut.call(ls, T, String(Date.now()));
      pousse();
    }
  };

  window.atelierSync = { tire: tire, pousse: pousse, conf: conf, CLES: CLES };
  if (conf()) {
    setTimeout(function () { sessionStorage.removeItem('atelier-sync-recharge'); }, 4000);
    tire().then(function () {
      pret = true;
      if (notee && !recharge) { sale = true; brut.call(ls, T, String(Date.now())); pousse(); }
    });
    document.addEventListener('visibilitychange', function () {
      if (document.visibilityState === 'visible') { sessionStorage.removeItem('atelier-sync-recharge'); tire(); }
    });
  }
})();
