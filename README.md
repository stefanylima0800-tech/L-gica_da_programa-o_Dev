# L-gica_da_programa-o_Dev
Conteúdo - Curso de Lógica e programação
IJCPM - Riomar Kennedy 

# COMANDOS INICIAIS DO GIT 

## CLONAR 
git clone
<!-- Para colar o caminho do repositorio 
utilize [SHIFT] + [INSERT] -->

## PRIMEIRA CONEXÃO DO USUARIO DO REPOSITORIO
git config --global user.email "stefanylima0800@gmail.com"
git config --global user.nome "Stefany Lima"

<!-- É importante estar conectado no github para
o sistema permitir atualização-->

## ROTINA PARA ATUALIZAR O REPOSITORIO
git add .
git commit -m "nome da atualização"
git push

## ROTINA PARA ATUALIZAR O LOCAL (DOWNLOAD)
git pull origin main 

## USO DO BRANCH
git branch 
<!-- listar as branch(ramos da arvore principal) -->

git switch -c nomenovabranch
<!-- criar uma nova branch -->

git switch nomedabranch
<!-- para mudar de branch -->

git push-u origin nomedabranch
<!-- sempre na primeira vez, depois
so use o git push -->
