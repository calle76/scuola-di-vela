'use strict';
/* L'elenco degli avvenimenti e' un file del gioco (js/avvenimenti.js), caricato dalla pagina e non da node: qui lo si legge tale e quale. ELENCO=file per provarne un altro */
const fs = require('fs'), path = require('path');
module.exports = new Function(fs.readFileSync(process.env.ELENCO || path.join(__dirname, '../../js/avvenimenti.js'), 'utf8') + '\nreturn AVV;')();
