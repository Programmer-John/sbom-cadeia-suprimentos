// Teste rápido (sem rede): valida o esquema e a emissão/verificação de token.
const assert = require('assert');
const jwt = require('jsonwebtoken');
const { criarApp, PedidoSchema } = require('./index');

assert.ok(criarApp());
assert.ok(PedidoSchema.safeParse({ cliente: 'Ana', email: 'ana@ex.com', itens: [{ sku: 'A1', qtd: 2 }] }).success);
assert.ok(!PedidoSchema.safeParse({ cliente: '', email: 'x', itens: [] }).success);
const t = jwt.sign({ sub: 'x' }, 's');
assert.strictEqual(jwt.verify(t, 's').sub, 'x');
console.log('selftest OK');
