/**
 * pedidos-api — aplicação-alvo do experimento SBOM.
 *
 * API REST mínima de pedidos. Ela existe apenas para dar um contexto realista às
 * 15 dependências diretas declaradas em package.json. Três delas estão PROPOSITALMENTE
 * em versões vulneráveis (ground truth do experimento):
 *   - lodash 4.17.15       (ex.: CVE-2020-8203, CVE-2021-23337, CVE-2020-28500)
 *   - minimist 1.2.5       (ex.: CVE-2021-44906)
 *   - jsonwebtoken 8.5.1   (ex.: CVE-2022-23539, CVE-2022-23540, CVE-2022-23541)
 *
 * NÃO use este código em produção.
 */
require('dotenv').config({ quiet: true });

const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const morgan = require('morgan');
const pino = require('pino');
const jwt = require('jsonwebtoken');
const _ = require('lodash');
const minimist = require('minimist');
const dayjs = require('dayjs');
const { v4: uuidv4 } = require('uuid');
const validator = require('validator');
const YAML = require('yaml');
const { z } = require('zod');
const { Command } = require('commander');

const logger = pino({ level: process.env.LOG_LEVEL || 'info' });

// Argumentos de linha de comando (minimist e commander, propositalmente redundantes)
const argv = minimist(process.argv.slice(2));
const program = new Command().option('-p, --port <n>', 'porta HTTP', '3000');
program.parse(process.argv.filter((a) => !a.startsWith('--secret')));
const PORT = Number(argv.port || program.opts().port);
const SECRET = process.env.JWT_SECRET || 'segredo-de-laboratorio';

// Esquema de validação de um pedido
const PedidoSchema = z.object({
  cliente: z.string().min(1),
  email: z.string().refine((e) => validator.isEmail(e), 'email inválido'),
  itens: z.array(z.object({ sku: z.string(), qtd: z.number().int().positive() })).min(1),
});

const pedidos = new Map();

function criarApp() {
  const app = express();
  app.use(helmet());
  app.use(cors());
  app.use(express.json());
  app.use(morgan('tiny'));

  // Login fictício: emite um JWT
  app.post('/login', (req, res) => {
    const token = jwt.sign({ sub: req.body.usuario || 'anon' }, SECRET, { expiresIn: '1h' });
    res.json({ token });
  });

  // Middleware de autenticação
  const auth = (req, res, next) => {
    try {
      req.user = jwt.verify((req.headers.authorization || '').replace('Bearer ', ''), SECRET);
      return next();
    } catch (e) {
      return res.status(401).json({ erro: 'não autorizado' });
    }
  };

  app.post('/pedidos', auth, (req, res) => {
    const r = PedidoSchema.safeParse(req.body);
    if (!r.success) return res.status(400).json({ erro: r.error.issues });
    // lodash.merge é exatamente a função afetada pela poluição de protótipo (CVE-2020-8203)
    const pedido = _.merge({ id: uuidv4(), criadoEm: dayjs().toISOString() }, r.data);
    pedidos.set(pedido.id, pedido);
    return res.status(201).json(pedido);
  });

  app.get('/pedidos', auth, (req, res) => {
    const lista = _.sortBy([...pedidos.values()], 'criadoEm');
    if (req.query.formato === 'yaml') return res.type('text/yaml').send(YAML.stringify(lista));
    return res.json(lista);
  });

  return app;
}

if (require.main === module) {
  criarApp().listen(PORT, () => logger.info(`pedidos-api ouvindo na porta ${PORT}`));
}

module.exports = { criarApp, PedidoSchema };
