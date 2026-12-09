"""Tela de metas animada, feita com Pygame.

Lê as metas do mesmo banco do Tkinter e mostra uma barra de progresso
para cada uma. As barras enchem aos poucos quando a janela abre.

Como rodar: python metas_pygame.py   (ou pelo botão "Metas animadas" do Tkinter)
"""
import pygame

from database.database import criar_tabelas, buscar_metas_com_id
from models.meta import MetaFinanceira

LARGURA = 800
ALTURA = 600
BRANCO = (255, 255, 255)
CINZA = (220, 220, 220)
PRETO = (30, 30, 30)
VERDE = (46, 125, 50)


class BarraProgresso:
    """Uma barra para cada meta. Ela enche de 0 até o percentual da meta."""

    def __init__(self, meta, y):
        self.meta = meta
        self.y = y
        self.alvo = min(meta.percentual(), 100)  # a barra para em 100%
        self.atual = 0

    def atualizar(self):
        # A cada quadro a barra cresce um pouco, até chegar no alvo.
        if self.atual < self.alvo:
            self.atual = min(self.atual + 2, self.alvo)

    def desenhar(self, tela, fonte):
        texto = f"{self.meta.nome}: {self.atual:.0f}%"
        tela.blit(fonte.render(texto, True, PRETO), (50, self.y))

        pygame.draw.rect(tela, CINZA, (50, self.y + 35, 700, 25))
        cor = VERDE if self.atual >= 100 else PRETO
        pygame.draw.rect(tela, cor, (50, self.y + 35, 7 * self.atual, 25))


class TelaMetas:
    """A janela do Pygame. Ela TEM várias barras (composição)."""

    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption("FinanControl - Metas")
        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.SysFont(None, 32)
        self.rodando = True

        criar_tabelas()
        metas = [
            MetaFinanceira(nome, objetivo, atual)
            for _id, nome, objetivo, atual in buscar_metas_com_id()
        ]
        # Cabem 5 metas na tela, uma embaixo da outra.
        self.barras = [BarraProgresso(meta, 100 + i * 90) for i, meta in enumerate(metas[:5])]

    def executar(self):
        """Loop do jogo: ler eventos, atualizar e desenhar, 60 vezes por segundo."""
        while self.rodando:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.rodando = False

            for barra in self.barras:
                barra.atualizar()

            self.tela.fill(BRANCO)
            self.tela.blit(self.fonte.render("Minhas metas", True, PRETO), (50, 40))

            if not self.barras:
                aviso = "Nenhuma meta cadastrada."
                self.tela.blit(self.fonte.render(aviso, True, PRETO), (50, 100))

            for barra in self.barras:
                barra.desenhar(self.tela, self.fonte)

            pygame.display.flip()
            self.relogio.tick(60)

        pygame.quit()


if __name__ == "__main__":
    TelaMetas().executar()
